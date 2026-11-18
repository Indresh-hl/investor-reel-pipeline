#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import http from "node:http";
import { spawn, spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

function findPython() {
  if (process.env.PYTHON_BIN && fs.existsSync(process.env.PYTHON_BIN)) return process.env.PYTHON_BIN;
  const candidates = process.platform === "win32"
    ? ["python", "python3", "D:\\AgentReach\\bin\\python.exe"]
    : ["python3", "python", "/opt/homebrew/bin/python3", "/usr/bin/python3"];
  for (const cmd of candidates) {
    const res = spawnSync(cmd, ["--version"], { stdio: "pipe" });
    if (res.status === 0) return cmd;
  }
  throw new Error("Python 3 not found. Install Python >= 3.9 or set PYTHON_BIN.");
}

function runDoctor(pythonBin) {
  const docPath = path.join(__dirname, "doctor.py");
  const res = spawnSync(pythonBin, [docPath, "--json"], { encoding: "utf-8" });
  if (!res.stdout) throw new Error(`doctor.py failed: ${res.stderr}`);
  const report = JSON.parse(res.stdout);
  if (!report.ready) {
    throw new Error(`Missing runtime dependencies: ${report.missing.join(", ")}. Run: ${pythonBin} "${docPath}" --install`);
  }
  return report;
}

class CDPClient {
  constructor(wsUrl) {
    this.ws = new WebSocket(wsUrl);
    this.id = 0;
    this.pending = new Map();
    this.ready = new Promise((resolve, reject) => {
      this.ws.addEventListener("open", resolve, { once: true });
      this.ws.addEventListener("error", reject, { once: true });
    });
    this.ws.addEventListener("message", (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(JSON.stringify(msg.error)));
        else resolve(msg.result);
      }
    });
  }

  async send(method, params = {}) {
    await this.ready;
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }

  close() {
    try { this.ws.close(); } catch {}
  }
}

async function waitForTarget(port, retries = 40) {
  for (let i = 0; i < retries; i++) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/json/list`);
      const targets = await res.json();
      const page = targets.find((t) => t.type === "page");
      if (page?.webSocketDebuggerUrl) return page.webSocketDebuggerUrl;
    } catch {}
    await new Promise((r) => setTimeout(r, 250));
  }
  throw new Error("Timed out waiting for headless Chromium/Edge CDP target.");
}

async function main() {
  const args = process.argv.slice(2);
  let previewDir = null;
  let previewFrames = null;
  const posArgs = [];
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--preview" && i + 2 < args.length) {
      previewDir = path.resolve(args[i + 1]);
      previewFrames = args[i + 2].split(",").map((x) => Number(x.trim())).filter(Number.isFinite);
      i += 2;
    } else {
      posArgs.push(args[i]);
    }
  }
  if (posArgs.length < 2) {
    console.error("Usage: node render_reel.mjs [--preview <dir> <f1,f2,...>] <episode_schema.json> <output.mp4>");
    process.exit(1);
  }

  const pythonBin = findPython();
  const envReport = runDoctor(pythonBin);
  const ffmpegBin = envReport.ffmpeg;
  const browserBin = envReport.browser;

  const schemaPath = path.resolve(posArgs[0]);
  const outputMp4 = path.resolve(posArgs[1]);
  const buildDir = fs.mkdtempSync(path.join(os.tmpdir(), "investor-reel-build-"));
  fs.mkdirSync(path.dirname(outputMp4), { recursive: true });

  console.log("0. Validating AUDIO_LOCKED schema...");
  const val = spawnSync(
    pythonBin,
    [path.join(__dirname, "validate_schema.py"), schemaPath, "--assets-dir", envReport.assets_dir],
    { stdio: "inherit" }
  );
  if (val.status !== 0) {
    throw new Error(`validate_schema.py failed with status ${val.status}`);
  }

  console.log("1. Preparing audio master & visemes...");
  const prep = spawnSync(
    pythonBin,
    [path.join(__dirname, "prepare_render_data.py"), schemaPath, buildDir, ffmpegBin],
    { stdio: "inherit" }
  );
  if (prep.status !== 0) {
    throw new Error(`prepare_render_data.py failed with status ${prep.status}`);
  }

  const bundlePath = path.join(buildDir, "render_bundle.json");
  const bundle = JSON.parse(fs.readFileSync(bundlePath, "utf-8"));
  const spritesDir = fileURLToPath(bundle.sprite_base_url);
  const stagePath = path.join(__dirname, "stage.html");

  const server = http.createServer((req, res) => {
    const cleanUrl = (req.url || "/").split("?")[0];
    if (cleanUrl === "/stage.html" || cleanUrl === "/") {
      res.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
      fs.createReadStream(stagePath).pipe(res);
      return;
    }
    if (cleanUrl.startsWith("/sprites/")) {
      const fname = decodeURIComponent(cleanUrl.slice("/sprites/".length));
      const fpath = path.join(spritesDir, path.basename(fname));
      if (fs.existsSync(fpath)) {
        res.writeHead(200, { "Content-Type": "image/png" });
        fs.createReadStream(fpath).pipe(res);
        return;
      }
    }
    if (cleanUrl.startsWith("/extra_sprites/")) {
      const fname = decodeURIComponent(cleanUrl.slice("/extra_sprites/".length));
      const fpath = path.join(buildDir, "extra_sprites", path.basename(fname));
      if (fs.existsSync(fpath)) {
        const ext = path.extname(fpath).toLowerCase();
        const mime = ext === ".jpg" || ext === ".jpeg" ? "image/jpeg" : "image/png";
        res.writeHead(200, { "Content-Type": mime });
        fs.createReadStream(fpath).pipe(res);
        return;
      }
    }
    res.writeHead(404);
    res.end("Not Found");
  });

  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
  const httpPort = server.address().port;
  bundle.sprite_base_url = `http://127.0.0.1:${httpPort}/sprites/`;
  if (bundle.extra_sprite_files && Object.keys(bundle.extra_sprite_files).length > 0) {
    bundle.extra_sprite_base_url = `http://127.0.0.1:${httpPort}/extra_sprites/`;
  }
  const bundleText = JSON.stringify(bundle);

  const totalFrames = bundle.schema.duration_frames;
  const fps = bundle.schema.fps || 30;
  const width = bundle.schema.canvas.width || 1080;
  const height = bundle.schema.canvas.height || 1920;

  const profileDir = path.join(buildDir, "browser_profile");
  fs.mkdirSync(profileDir, { recursive: true });
  const cdpPort = 9200 + Math.floor(Math.random() * 600);

  console.log(`2. Launching headless browser: ${path.basename(browserBin)}`);
  const browserArgs = [
    "--headless=new",
    "--disable-gpu",
    "--no-first-run",
    "--no-default-browser-check",
    `--remote-debugging-port=${cdpPort}`,
    `--user-data-dir=${profileDir}`,
    `--window-size=${width},${height}`,
    "about:blank",
  ];
  if (process.platform === "linux") {
    browserArgs.push("--no-sandbox", "--disable-dev-shm-usage");
  }
  const browser = spawn(browserBin, browserArgs, { stdio: "ignore" });

  let cdp = null;
  try {
    const wsUrl = await waitForTarget(cdpPort);
    cdp = new CDPClient(wsUrl);
    await cdp.send("Page.enable");
    await cdp.send("Runtime.enable");
    await cdp.send("Emulation.setDeviceMetricsOverride", {
      width,
      height,
      deviceScaleFactor: 1,
      mobile: false,
    });

    await cdp.send("Page.navigate", { url: `http://127.0.0.1:${httpPort}/stage.html` });
    await new Promise((r) => setTimeout(r, 800));

    console.log("3. Loading & keying 14 Investor sprites...");
    const initRes = await cdp.send("Runtime.evaluate", {
      expression: `window.initBundle(${bundleText})`,
      awaitPromise: true,
      returnByValue: true,
    });
    if (initRes.exceptionDetails) {
      throw new Error(`stage initBundle error: ${JSON.stringify(initRes.exceptionDetails)}`);
    }

    if (previewDir && previewFrames?.length) {
      fs.mkdirSync(previewDir, { recursive: true });
      for (const f of previewFrames) {
        await cdp.send("Runtime.evaluate", {
          expression: `window.renderFrame(${f})`,
          returnByValue: true,
        });
        const shot = await cdp.send("Page.captureScreenshot", { format: "png" });
        const outPng = path.join(previewDir, `preview_f${f}.png`);
        fs.writeFileSync(outPng, Buffer.from(shot.data, "base64"));
        console.log(`   preview saved: ${outPng}`);
      }
      return;
    }

    console.log(`4. Rendering ${totalFrames} frames @ ${fps}fps -> ${outputMp4}`);
    const ffmpeg = spawn(
      ffmpegBin,
      [
        "-y",
        "-f", "image2pipe",
        "-vcodec", "png",
        "-framerate", String(fps),
        "-i", "-",
        "-i", bundle.audio_master,
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "18",
        "-preset", "medium",
        "-r", String(fps),
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "48000",
        "-shortest",
        "-movflags", "+faststart",
        outputMp4,
      ],
      { stdio: ["pipe", "inherit", "inherit"] }
    );

    const ffmpegDone = new Promise((resolve, reject) => {
      ffmpeg.on("close", (code) => (code === 0 ? resolve() : reject(new Error(`ffmpeg exited ${code}`))));
      ffmpeg.on("error", reject);
    });

    for (let f = 0; f < totalFrames; f++) {
      await cdp.send("Runtime.evaluate", {
        expression: `window.renderFrame(${f})`,
        returnByValue: true,
      });
      const shot = await cdp.send("Page.captureScreenshot", { format: "png" });
      const buf = Buffer.from(shot.data, "base64");
      if (!ffmpeg.stdin.write(buf)) {
        await new Promise((r) => ffmpeg.stdin.once("drain", r));
      }
      if (f % 150 === 0 || f === totalFrames - 1) {
        console.log(`   frame ${f + 1}/${totalFrames} (${(((f + 1) / totalFrames) * 100).toFixed(1)}%)`);
      }
    }

    ffmpeg.stdin.end();
    await ffmpegDone;
    console.log(`DONE! Exported: ${outputMp4}`);
  } finally {
    if (cdp) cdp.close();
    try { browser.kill("SIGTERM"); } catch {}
    server.close();
    try { fs.rmSync(buildDir, { recursive: true, force: true }); } catch {}
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
