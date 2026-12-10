# Security policy · 安全政策

This policy applies to every repository in the
[pillars-infra](https://github.com/pillars-infra) organization that does not
publish its own `SECURITY.md`. A repository's own policy adds product-specific
boundaries on top of this one.

本政策適用於 pillars-infra 組織中所有未自行提供 `SECURITY.md` 的 repository。

## Report a vulnerability privately · 私下回報漏洞

Do not open a public issue, pull request or discussion for a suspected
vulnerability. Use GitHub private vulnerability reporting on the affected
repository: open its **Security** tab and choose **Report a vulnerability**
(`https://github.com/pillars-infra/<repository>/security/advisories/new`).

請勿以公開 issue、PR 或 Discussion 回報疑似漏洞，請在受影響 repository 的 Security 分頁使用 private vulnerability reporting。

Include, when available:

- the affected release, chart values and Kubernetes version;
- the security boundary crossed and the expected behavior;
- a minimal reproduction without production credentials or private topology;
- impact, prerequisites, and whether exploitation changes cluster or network state.

Never include credentials, private keys, tokens, packet contents, private
topology or raw production telemetry. If such evidence is essential, describe
it in the private advisory first and wait for handling instructions.

## Supported versions

Security fixes target the newest tagged release and the default branch. Older
releases receive a backport only when the issue is severe and the fix does not
change the public contract; otherwise upgrade to the newest signed release.

## Response

Pillars Cloud is maintained by a small team. A complete private report is
acknowledged as soon as practical, and the target is within 3 business days.
Remediation and disclosure are coordinated in the private advisory. After a
fix ships, a signed release and, when appropriate, a GitHub security advisory
publish the affected versions, severity, credit, mitigation and upgrade path.

## Customer deployments

Customer environments, including RE8CH, run the same public releases. A
vulnerability report about a customer's private deployment still goes through
the advisory of the affected product repository; do not include that
customer's topology or identities in the report.
