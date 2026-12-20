# Sentry Tracing Token Leak Demo

This Python example demonstrates how Sentry's tracing capabilities can help identify a high percentage of token leaks and silent errors. It simulates API calls with a potentially exposed token and various non-crashing errors like database connection issues or missing configurations.

## Language

`python`

## How to Run

1. Set your SENTRY_DSN environment variable.
2. Run the script: python main.py
3. Observe traces and errors in your Sentry project.

## Original Article

This example accompanies the Turkish article: [Sentry Agent Tracing ile 96% Token Sızıntısı ve 3 Sessiz Hata Tespiti](https://fatihsoysal.com/blog/sentry-agent-tracing-ile-96-token-sizintisi-ve-3-sessiz-hata-tespiti/).

## License

MIT — see [LICENSE](LICENSE).
