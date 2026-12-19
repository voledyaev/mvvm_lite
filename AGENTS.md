# Working on mvvm_lite

Read `CONTRIBUTING.md` before changing the public API. Keep the package small
and free of runtime dependencies beyond Flutter. Explain why an API belongs
in the package and document each public member.

Check `README.md`, the API docs and lifecycle tests before changing lazy
creation, ownership or disposal. Cover behavior changes with a regression test
and update `CHANGELOG.md`. Keep the example's SDK requirements separate from
the library's minimum SDK.

Run `flutter pub get`, `flutter analyze` and `flutter test` for library changes.
Run `flutter test` in `example/` when changing the example. Check the archive
with `dart pub publish --dry-run` after changing packaging rules. Tooling or
test changes alone do not require a release.

Preserve uncommitted work. Keep private notes out of the repository.
Do not append automatic AI coauthor or generator signatures to commit messages.
