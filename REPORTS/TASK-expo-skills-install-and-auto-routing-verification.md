# Task Verification

## Title
Expo skills install and auto-routing

## Verification Performed
- Confirmed the canonical brain-owned Expo skill packages exist under `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/`.
- Confirmed the canonical packages retained upstream `references/` and `scripts/` directories where present.
- Confirmed Cursor mirror packages exist under `/Users/apache/.cursor/skills/`.
- Confirmed Codex mirror packages exist under `/Users/apache/.codex/skills/`.
- Compared the relative file sets and SHA-256 hashes across brain, Cursor, and Codex packages.
- Confirmed the new `AGENTS.md` routing rule points future agents at the canonical brain-owned Expo skill set.

## Verification Result
- All 12 imported Expo skills validate with `quick_validate.py`.
- Brain, Cursor, and Codex contain identical file sets and SHA-256 hashes for every imported Expo skill file.

## Evidence
- `building-native-ui`
  - file count: 15
  - `SKILL.md`: `eead712be78fbd04db28c908c541252fe7227cc5ab6807559a1b6a58d29955a7`
- `expo-api-routes`
  - file count: 1
  - `SKILL.md`: `40fd32bbc2ad02a85d7a635c62cc507fc91def5da4de23fc8a360a285cae1b16`
- `expo-cicd-workflows`
  - file count: 4
  - `SKILL.md`: `fc6215888ae5754767b9f2a3e9f2aed7a4202b8fa9a3753355a2401f4bc97df8`
- `expo-deployment`
  - file count: 6
  - `SKILL.md`: `0580d0e6aff7d11c6bd8a3dfaa99aceb7cdf0883869dc55003f9f9a8f3d9d014`
- `expo-dev-client`
  - file count: 1
  - `SKILL.md`: `f093da06a06412306dc1120a6b90fb58316889e3cfd5af9c0216711de324cf89`
- `expo-module`
  - file count: 6
  - `SKILL.md`: `000ab1f5286e8e97f810c83284c3365b0331b0841985a4107bfd85d4bd87b03c`
- `expo-tailwind-setup`
  - file count: 1
  - `SKILL.md`: `4e6b52dd181772dde54247abfa8308c96c7fa77208a82fdebde08a1c887662f7`
- `expo-ui-jetpack-compose`
  - file count: 1
  - `SKILL.md`: `ff9e986ac7a8567e5f3c99cee7fd4763d10016a48f5ab9fcbfbcdede8ee20b8f`
- `expo-ui-swift-ui`
  - file count: 1
  - `SKILL.md`: `80b027fc436cb3b31256e661533b892140b37a1eed0f7e9347c54ed9282a8889`
- `native-data-fetching`
  - file count: 2
  - `SKILL.md`: `fe252cf3f68fbbe9e0134b0a616a708ef1187eaa4b17fa1f2e5b6d5fe6816840`
- `upgrading-expo`
  - file count: 7
  - `SKILL.md`: `656fc6c7f0085f3c9bbb63820a13918ee0babadcd749ecb19a567c1666567f27`
- `use-dom`
  - file count: 1
  - `SKILL.md`: `eea5f8f6428d20d69041f8c06a9d9d769adb1bbcf404a0cb29ac86840f678ff1`

## Conclusion
- The Expo skills are now installed as brain-owned canonical packages.
- Cursor and Codex both have verified mirrors of the full imported set.
