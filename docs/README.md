# Zeltix

**Zeltix** is a high-performance, browser-native repository visualization engine and interactive code-evolution timeline builder. Engineered for software architects, engineering managers, and open-source maintainers, Zeltix transforms raw Git commit histories into real-time, hardware-accelerated visual narratives without requiring local command-line dependencies, server-side rendering farms, or manual screen-recording workarounds.

---

## Table of Contents

1. [Overview](#overview)
2. [Key Features](#key-features)
3. [Architecture and Rendering Pipeline](#architecture-and-rendering-pipeline)
4. [The `.ztlx` File Specification](#the-zltx-file-specification)
5. [Installation and Setup](#installation-and-setup)
6. [Quick Start Guide](#quick-start-guide)
7. [Configuration Reference](#configuration-reference)
8. [CLI and Programmatic API](#cli-and-programmatic-api)
9. [Exporting and Media Pipeline](#exporting-and-media-pipeline)
10. [Privacy and Contributor Anonymization](#privacy-and-contributor-anonymization)
11. [Performance Benchmarks](#performance-benchmarks)
12. [Roadmap](#roadmap)
13. [Contributing](#contributing)
14. [License](#license)

---

## Overview

Traditional repository visualization tools require complex local setups, native graphics libraries, or heavy server-side video encoding pipelines. Furthermore, existing web-based wrappers frequently omit direct video export capabilities, lack granular timeline scrubbing, or force distracting contributor avatars onto the canvas.

Zeltix solves these bottlenecks by combining a WebGPU/WebGL2 force-directed graph engine with a deterministic timeline scrubber and a client-side WebCodecs export pipeline. Whether analyzing a microservice over a single sprint or rendering a decade of monorepo evolution, Zeltix delivers smooth 60 FPS playback and lossless native exports directly inside modern browsers or headless CI environments.

---

## Key Features

* **Zero-Backend Browser Rendering:** Parses Git logs, diff trees, and branch topologies entirely in WebAssembly (Rust-compiled core) with zero server uploads required for private repositories.
* **Interactive Multi-Track Timeline:** Scrub forward and backward through commit history, jump to specific release tags, filter by directory subtrees, and inspect commit velocity heatmaps in real time.
* **Native Lossless Video Export:** Built-in WebCodecs and FFmpeg.wasm encoding pipeline allowing one-click `.mp4`, `.webm`, and `.gif` exports at up to 4K resolution and 60 FPS—eliminating external screen-capture artifacts.
* **Configurable Contributor Display:** Toggle contributor nodes, hide faces/avatars by default for clean architectural reviews, or group activity by team and domain.
* **Portable Project Snapshots (`.zltx`):** Save, share, and version-control complete visualization states, camera keyframes, and timeline annotations in a compact binary container.
* **Custom Shader Themes:** Includes built-in visual presets ranging from high-contrast technical blueprints to translucent neural glassmorphism layers.

---

## Architecture and Rendering Pipeline

Zeltix separates data ingestion, spatial layout calculation, and frame rasterization into three decoupled worker threads to guarantee main-thread UI responsiveness:

1. **Ingestion Worker (`zeltix-parser`):** Written in Rust and compiled to WASM, this module streams commit trees, calculates file churn metrics, and builds a temporal quadtree index. Repositories with up to 250,000 commits are indexed in under 4.5 seconds.
2. **Physics & Layout Worker (`zeltix-sim`):** Executes a Barnes-Hut force-directed directory tree simulation using shared memory (`SharedArrayBuffer`). Directory nodes act as gravitational anchors while file nodes dynamically bloom, pulse, and decay based on commit frequency and recency.
3. **Render Canvas (`zeltix-gpu`):** Utilizes WebGPU (with automatic fallback to WebGL2) to batch-render millions of spline edges, file particles, and typography glyphs in minimal draw calls.

---

## The `.ztlx` File Specification

Zeltix introduces the **`.zltx`** (Zeltix Timeline Archive) format—a self-contained binary project file designed for sharing interactive repository visualizations without exposing underlying source code.

### Container Structure

A `.zltx` archive uses a standard-compressed Message pack payload wrapped in a 32-byte magic header:

| Offset | Size | Field | Description |
| :--- | :--- | :--- | :--- |
| `0x00` | 4 bytes | `Magic` | ASCII bytes `Z L T X` (`0x5A 0x4C 0x54 0x58`) |
| `0x04` | 2 bytes | `Version` | Major/Minor schema version (currently `0x01 0x00`) |
| `0x06` | 2 bytes | `Flags` | Bitmask for encryption, anonymization, and embedded assets |
| `0x08` | 8 bytes | `Timestamp` | Unix epoch creation timestamp (UTC) |
| `0x10` | 16 bytes | `Checksum` | BLAKE3 integrity hash of the compressed payload |
| `0x20` | Variable | `Payload` | Compressed timeline graph, camera keyframes, and theme config |

Because `.ztlx` files store only structural metadata, file paths (optionally hashed), and commit timestamps, teams can safely distribute `.zltx` files externally for presentations, audits, or post-mortems without leaking proprietary source diffs.

---

## Installation and Setup

### Web Application (Self-Hosted)

Deploy Zeltix as a static single-page application using Node.js 20+ or Docker:

```bash
git clone https://github.com
cd zeltix
npm install
npm run build
npm run preview
