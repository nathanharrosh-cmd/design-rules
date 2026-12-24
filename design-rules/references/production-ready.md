# Production-ready product

Read this as soon as accounts, data or payments are involved. A brochure site does not need all of it: choose the simplest architecture that meets the need.

## Plan for

- **Authentication**: a proven solution rather than a homemade one; secure sessions; account recovery.
- **Permissions**: checked on the server for every request. Hiding a button protects nothing.
- **Isolation**: a user can neither read nor change another user's data, even by altering an ID in the URL.
- **Validation**: on the server, even if the form already validates.
- **Secrets**: never in client code or in Git.
- **Payments**: a specialized provider; amounts calculated and webhooks verified on the server.
- **Common risks**: injection, XSS, CSRF, SSRF, vulnerable dependencies, missing rate limiting. Reference: [OWASP Top 10](https://owasp.org/www-project-top-ten/).
- **Personal data**: minimal collection, deletion possible, local obligations such as GDPR.

## Tell the truth about status

| Feature | Status | Tested |
|---|---|---|
| Sign-in | Operational / Simulated / Missing | Yes / No, how |

Document dependencies, environment variables and remaining security tests. Flag a simulation in the deliverable itself, not just in the code.
