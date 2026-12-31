## 0.7.1

- Fix used CSS being removed with newer versions of `justhtml`, which sanitize HTML by default. `justhtml>=1.22.0` is now required.

## 0.7.0

- Support [`dj-cinch`](https://github.com/adamghill/dj-cinch) without `django-compressor` installed.

## 0.6.0

- Much better modern CSS support via `tinycss2`.
- Use `justhtml` for parsing HTML.
- Much improved performance.

## 0.5.1

- Allow programmatic use without installing `click` ([#23](https://github.com/adamghill/refreshcss/pull/23) by [Tobi-De](https://github.com/Tobi-De)).

## 0.5.0

- Restructure internal code to make it easier to use as a library.

## 0.4.0

- Add CLI by ([#18](https://github.com/adamghill/refreshcss/pull/18) by [tobiasmboelz](https://github.com/tobiasmboelz)).
- Support for parsing root pseudo-class.
- Support for parsing at-rules.

## 0.3.0

- Basic support for CSS attributes.

## 0.2.1

- Remove unused id selectors from CSS.
- Remove unused element selectors from CSS.
- Handle * in CSS rules.

## 0.1.0

- Remove unused classes from CSS.
- Support for Django/Jinja templates.
- Basic `django-compressor` filter.
