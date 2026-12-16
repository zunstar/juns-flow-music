# JUNS Flow Music

[한국어](README.ko.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md)

Write a hook, compare two rhythm sketches and plan lyric visuals locally. Open studio.html to time lyrics and select images. Google Flow Music is optional. This project is independent of Google.

## Alpha quick start

Requires macOS 27 or Windows 11 26H2 (build 26300). Windows desktop testing is pending. Use Node 26 LTS or an existing Node 22 or 24 LTS. The first run downloads a managed Python environment into your home directory. No repository clone is needed for the npm alpha.

```sh
npx -y @zunstar/flow-music@alpha doctor
```

Choose one client, then restart it.

```sh
codex mcp add juns-flow-music -- npx -y @zunstar/flow-music@alpha
claude mcp add --scope user juns-flow-music -- npx -y @zunstar/flow-music@alpha
```

For other local stdio clients, use command `npx` and arguments `["-y", "@zunstar/flow-music@alpha"]`. If the alpha is not yet available, run `npm pack --ignore-scripts` in a source checkout and replace `npx -y @zunstar/flow-music@alpha` with `npx -y --package="/absolute/path/zunstar-flow-music-0.1.0-alpha.5.tgz" juns-flow-music`.

## Try a local demo

```sh
npx -y @zunstar/flow-music@alpha demo
```

The demo creates two WAV sketches. Start with `studio_guide` and `start_song`. Projects stay in `~/.juns-flow-music/projects`. Keep a backup before removing your runtime.

## Optional browser access

Install [JUNS Browser](https://github.com/zunstar/juns-browser) once for both apps. Open the service in Chrome and click the JUNS Browser icon on one tab per service. Click again to revoke. Local editing works without Chrome. Never share sensitive tabs. Your AI provider may receive tool results. Confirm credit usage before generating content.
