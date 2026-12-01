Changelog
=========


1.0.1 (unreleased)
------------------

- Nothing changed yet.


1.0.0 (2026-12-01)
------------------

- Migrated to Plone 6.2 (Python >= 3.11), Plone 4.3, 5.2, 6.0 and 6.1 support dropped.
  Native (PEP 420) namespace packages. Dropped the upgrade step to 1001.
  [chris-adam]


0.5.0 (2025-11-25)
------------------

- Added Plone 6.1 version in buildout.
  [chris-adam]
- Added controlpanel icon
  [sgeulette]
- Upgraded zc.buildout
  [sgeulette]

0.4 (2024-06-07)
----------------

- Use `fti.Title()` that is a i18n `Message` instance to manage settings
  `portal_types` vocabulary.  Also sort vocabulary by term title.
  [gbastien]

0.3 (2023-11-27)
----------------

- Removed catalog metadata `internal_number`, added upgrade step to 1001.
  [gbastien]

0.2 (2023-05-31)
----------------

- Made compliant with Plone 4.3, 5.2 and 6.0
  [sgeulette]
- Ordered imports & improved docstring
  [sgeulette]
- Factorized increment/decrement functionnality in `settings.increment_nb_for`,
  `settings.decrement_nb_for` and `settings.decrement_if_last_nb` functions.
  Added helper function `settings.set_settings`.
  [gbastien]
- Fixed `ConnectionStateError` while setting `registry[TYPE_CONFIG]`
  in tests and profile is applied several times.
  [gbastien]

0.1 (2017-05-31)
----------------

- Initial release.
  [sgeulette]
