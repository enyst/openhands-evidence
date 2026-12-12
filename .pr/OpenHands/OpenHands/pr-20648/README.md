# Profile sizing

https://github.com/OpenHands/OpenHands/pull/20648

Captured 2026-12-12. Baseline `7f5e5a72019ae732718dd9710185f4bc548780e8`; PR head `554948e892a7bce62c0d22826b16c7fdeb4e6007`; after capture from local combined revision `17e515e5f3d8c34a7c36e203e8138cbee4762b08`. See `verification.json` for exact owner hashes, source provenance and measured results.

Reconstruct the after tree from the four public PR commits:

```sh
git checkout --detach 7f5e5a72019ae732718dd9710185f4bc548780e8
git cherry-pick 554948e892a7bce62c0d22826b16c7fdeb4e6007
git cherry-pick 8be24f0f39df3a6703f2662ea028e6b8ad769578
git cherry-pick 157f0eb54f796e826117f0645619e2a547e724b9
git cherry-pick c73dc8d7483db2548ee6b4f4adc13000606fbba6
```

Live checks use the repository's read-only verify-openhands skill: `control-openhands launch --new`, `doctor`, `onboard --skip`, the saved DeepSeek Flash App Proxy profile, a disposable `fixture git-repo`, and ordinary UI controls. The local integration checkout passed 264 selected tests and full lint/typecheck (35 warnings, zero errors).

Named widths, grid and font metrics; the same editor scroll cap.

Phone overflow is an observed preexisting issue, preserved and documented.

Video is an edited, labeled excerpt from actual control-openhands recordings, with a quiet original synthesized ambience tone. UI captures are unchanged apart from proportional video scaling and labels outside the captured image.

AI-generated review material on Engel Nyst's behalf.
