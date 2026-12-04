# RelayTV HA 0.7.0

Localize RelayTV Home Assistant setup, reauthentication, reconfiguration, and
sidebar options across all nine supported RelayTV languages. It requires Home
Assistant 2026.7 or newer.

## Highlights

- Add complete config-flow and options-flow translations for Spanish (`es`),
  German (`de`), French (`fr`), Brazilian and generic Portuguese (`pt-BR`,
  `pt`), Japanese (`ja`), Polish (`pl`), Arabic (`ar`), and Hebrew (`he`)
  alongside English (`en`).
- Add localized `config.abort` messages (`already_configured`,
  `reauth_successful`, and `reconfigure_successful`) across `strings.json` and
  all translation files.
- Enforce `strings.json` / `en.json` parity, BCP-47 translation filenames, exact
  key-tree parity, and `{placeholder}` parity in automated CI tests.

## Compatibility and deployment

- Existing configuration and optional API tokens are reused without migration.
- The minimum supported Home Assistant version remains 2026.7.
- Pair with RelayTV server `0.14.0` or newer for full nine-language `/ui` and TV
  surface localization.

Breaking changes: None.

## Verification

- All 98 automated tests and Ruff checks pass, including translation schema and
  parity validation in `tests/test_translations.py`.
- GitHub Actions CI (`Tests`, `Hassfest`, and `HACS validation`) validates the
  translation catalogs and `manifest.json` before tagging.

## Upgrade

Install 0.7.0 through HACS when published and restart Home Assistant. Existing
entries and optional API tokens are reused without reconfiguration. The HACS
archive remains flat, with `manifest.json` directly at its root for installation
under `/config/custom_components/relaytv/`.
