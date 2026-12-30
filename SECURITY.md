# Security configuration

This repository currently contains Django configuration and documentation,
not the full runnable application. Do not deploy it until the missing
application source is restored and integration tests pass.

For local development, export `DJANGO_DEBUG=true`, an explicit
`DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,[::1]`, and a random stable
`DJANGO_SECRET_KEY` in your shell. Generate a key locally using
`python -c 'import secrets; print(secrets.token_urlsafe(48))'`.
Never commit it. If debug is explicitly enabled and no key is configured,
a new ephemeral key is generated at process startup (sessions will not
survive restarts).

For HTTPS deployment, debug defaults to false; a strong key and explicit
hostnames are mandatory. Secure session/CSRF cookies and HTTPS redirection
are enabled by default outside debug mode. Configure your reverse proxy
correctly before enabling public traffic.

The previously committed Django development key must never be reused.
Rotate it in any existing deployment. Old Git commits may still contain it;
this change deliberately does not rewrite history.

Run configuration-only tests: `python -m unittest discover -s tests -v`.
