# Where is software security going because of AI?

AI has become *profoundly* better at finding vulnerabilities in software. Vulnerabilities that have sat dormant for years are getting found. Current AI can typically fix simple vulnerabilities, and sometimes complex ones. Current AI can also find configuration errors and, again, fix some of them.

What does this mean for the future? Here’s where I think this is going.

# Near-term “Vulnpocalypse”

We face a *bumpy ride* in the near term. Vulnerabilities will be discovered at an unprecedented rate, affecting both major and niche software. During this "Vulnpocalypse" software developers will struggle to manage the vulnerability report volume and their fixes. Current AI is less good at fixes (it only gets multi-file fixes correct around half the time), so unless AI gets dramatically better, humans will be busy. Operational systems *will* be broken into, with unhappy results. I estimate this first period will last about 3 years (through 2029\) because of its scale, though its “end” will be fuzzy.

Spread-out remediation won't be a good option: multiple AI systems (including attackers’) will find the same bugs nearly simultaneously. The [Akrites project](https://akrites.org/) was set up in part to address duplicate reports. [Google’s “Project Zero” is reducing disclosure windows over time](https://projectzero.google/2026/11/disclosure-policy.html). As they noted, LLMs enable attackers to exploit flaws more quickly, making immediate remediation critical. Projects that proactively hardened systems, such as the Linux kernel (via its [Self-Protection Project](https://kspp.github.io/)) and curl, will be better off. Others will struggle even more to keep pace. In their hurry, they’ll make mistakes that will *also* cause problems.

The software projects that didn’t prioritize security now face a huge accumulation of technical debt. ***The balloon payment is now due***.

Developers need to aggressively use AI to help find & fix vulnerabilities. We in the OpenSSF just released a new free course, “[Finding and Fixing Vulnerabilities Using AI (LFD126)](https://training.linuxfoundation.org/training/finding-and-fixing-vulnerabilities-using-ai-lfd126/), to help you learn how to do that. AI is more effective with knowledgeable humans.

Developers must also adopt leaders' other practices, for example, systematically prevent common vulnerability classes, harden systems and their build pipelines, establish automated testing including negative testing, and automate release pipelines. If they don’t, they’ll be even *more* overwhelmed.

Organizations deploying software must enable rapid updates through automated testing and phased delivery, rather than relying on slow human reviews. For high-risk operational technology (OT) systems where updates are costly or risky, architecture must strictly prevent untrusted data from reaching critical components. Too many “isolation” mechanisms are pure fantasy. Keep critical control systems physically isolated and entirely off the Internet\!

# New normal

Once we’re past this transition period, a *new normal* will start to emerge. The *new normal* will bring software to *near-zero* vulnerabilities if it’s not growing significantly and is well maintained. Codebases are finite, so defects are finite. As with the temporary spikes seen in static analysis security testing (SAST) and coverage-guided fuzzing, AI's initial flood will find and eventually exhaust a pool of hidden vulnerabilities.

If that software grows significantly, though, its security may be a problem. Current AI is decent at writing functional code, especially simple straight-line code. However, it’s not so great at writing *secure* code. It was trained on insecure code; you shouldn’t expect anything different\! Using AI to help find and fix vulnerabilities in generated code will help, but unless the AI gets *much* better, significantly increased software sizes will work against security, stretching out the time before such software is adequately secure.

Obviously unmaintained software won’t improve. If it’s important open source software (OSS), it’ll probably be forked. Maintainers who refuse to use or read reports from AI (the “AI Amish”) will find that their projects aren’t safe to use when security matters. If it’s OSS that must be secure, it’ll also eventually be forked by maintainers willing to fix AI-discovered defects. Replacements will also be developed for essential, insecure closed software, though switching and deployment may take a long time.

Many organizations will struggle to deploy the fixed software and fix their configurations. Organizations slow to patch and reconfigure will repeatedly suffer breaches until forced by competition or leadership turnover to modernize. They’ll eventually learn to rapidly update and harden, or switch to services that do.

# Rise of Formal Methods

Post-flood, users will demand better software assurance to prevent recurrence. They’ll ask what can be done better. This will drive us in a surprising direction: the significant adoption of formal methods.

Formal methods can mathematically *prove* that software will or won’t do something. They’ve been around for a long time, but they’ve historically been too expensive to widely apply. AI is *really good* at the “boring proofs” needed to implement formal methods, making them finally *affordable*. It’ll also be easier to make components’ proofs once their vulnerabilities are removed. I think we’ll see many sub-components proven with formal methods, and over time, increasingly larger components will be proven (their sub-components’ proofs will make it easier). As that happens, the software will become *provably* unassailable in many ways.

There’s a reasonable hope that, in 20 years, security vulnerabilities will be in the news… because they’re so rare that they’re newsworthy. I look forward to that world.

# What to do now

We at OpenSSF offer practical training and guides to help you build secure open source software. Start exploring our resources today:

* [Finding and Fixing Vulnerabilities Using AI (LFD126)](https://training.linuxfoundation.org/training/finding-and-fixing-vulnerabilities-using-ai-lfd126/)  
* Access our [secure software development guides](https://openssf.org/resources/guides/).  
* Get started with our [free security education](https://openssf.org/training/).

# Image

![](images/where-software-security-going-because-ai-david-a-wheeler-smkse/image1.png)  
A 3D animated-style panoramic illustration showing a human holding a clipboard and a small robot standing in light rain on the left, looking ahead along a path representing the future of software security. In the stormy center-left, dark clouds rain fiery lava drops and colorful scanning beams onto cracked, magma-filled ground beside a red balloon labeled "DEBT," while a helmeted penguin sits sheltered under a riveted steel umbrella. Moving right, the storm shrinks into a small, sad cloud dripping a few tiny red drops over smooth stone pavers before opening into a bright sunrise. On the far right, the path transforms into glowing geometric tiles beneath a translucent blue-and-gold canopy etched with mathematical logic symbols and "Q.E.D.," where a single red drop bounces harmlessly off the roof as a tiny flying camera drone with a "BREAKING NEWS" sign films it.

# Links

Google’s Project Zero “Policy and Disclosure: 2026 Edition”  
[https\://projectzero.google/2026/11/disclosure-policy.html](https://projectzero.google/2026/11/disclosure-policy.html)

Linux Kernel Self-Protection Project [https\://kspp.github.io/](https://kspp.github.io/)
