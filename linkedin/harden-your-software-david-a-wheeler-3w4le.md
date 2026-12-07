# Harden your software

AI is *good* at finding software vulnerabilities. Attackers are *already* using AI to find and exploit software. Software developers must now use AI defensively, combining three approaches:

1. Keep components **up to date,** including *automating* updates. See my post *Accelerate Deployment for the Vulnerability Tsunami*.  
2. **Find and fix** vulnerabilities in software you develop. I’m working on a course about that.  
3. **Harden** your software so successful attacks are unlikely and/or will have lower impact.

Let’s focus on that third part (hardening) with some examples.

# Validate input

A simple way to increase security *and* reliability is to make software *picky* about input. If input should be a number, *only* accept a number. For alphanumeric part numbers, *at least* restrict input to alphanumerics, and ideally verify them. Many attacks rely on absurd inputs, like including double quotes in numbers; thwart those attacks with robust input validation.

Don’t depend *solely* on input validation; also apply other best practices:

* When generating SQL, use parameterized statements to automatically correctly escape data values.  
* When generating HTML from a web application, use a template engine to automatically escape HTML (countering XSS attacks).

But input validation helps\!

# Limit the value of secrets

Security often depends on secrets. If practical, *eliminate* or *reduce* the value of secrets. For example, if you’re creating a server, *don’t* store passwords in the clear. Instead, store their password hash (ideally with argon2id, but at least use bcrypt or PBKDF2), or switch to public/private approaches like passkeys.

For example, the OpenSSF Best Practices Badge website once stored client user IDs inside a client-side cookie. The cookie was protected by a server-side secret. This is fine *if* the attacker never gains that secret. However, an attacker who *does* gain that secret could spoof *any* user (including admins\!). We hardened it so the user instead receives a cryptographically random session id, protected by a secret, and the server maintains a table mapping a session id’s cryptographic hash to its user id. The secret became an *extra* layer; an attacker who possesses the secret *and* can read the session table *still* can’t spoof another user.

If you can’t eliminate a secret, try automatically rotating it to limit its value. This counters attacks using stale data (e.g., backups).

# Select secure OSS components

Modern software development reuses components, almost always open source software (OSS). Choose your OSS carefully. If the OSS is important to your organization, work with the OSS maintainers and consider becoming a co-maintainer, to help ensure the OSS will best meet your needs (including security).

# Memory safety

Most vulnerabilities in C or C++ code involve memory safety. Writing in a memory-safe language *completely* eliminates those kinds of vulnerabilities. Prefer memory-safe languages. Consider rewriting parts of existing code in memory-safe languages, where practical, if it handles untrusted data.

# Enable hardening

Enable mechanisms specifically designed for hardening:

* In web applications, set a rigorous Content Security Policy (CSP) that ensures JavaScript and CSS are in *separate* files from HTML.  
* For C and C++, apply the OpenSSF’s Compiler Options Hardening Guide for C and C++.  
* Harden component configuration.

# Conclusions

If you develop software, make it hard to exploit. Learn how to develop secure software, including how to harden. The EU Cyber Resilience Act (CRA) *requires* products to be secure by design.

We at the OpenSSF provide some free courses, *Developing* *Secure Software (LFD121)* and *Secure AI/ML-Driven Software Development (LFEL1012)*. Take them\! We focus on securing OSS, from its development through use. We at OpenSSF have many other guides and tools that may help you. Please check them out, or join us if you’re interested in helping\!

![](images/harden-your-software-david-a-wheeler-3w4le/image1.jpg)  

