# Develop Software? We’re Systems Engineers Now

Develop software? You’re now a systems engineer, whether you *wanted* the job or not, for what you build *and* for your development processes.

For decades, we’ve built software-based systems from at least two types of parts: programs and humans. We’ve had decades to learn how to combine them. But generative artificial intelligence (AI) adds a third *new* type of part. Each type has characteristic weaknesses.

We can deal with this… but that requires *systems engineering*. The [*Systems Engineering Body of Knowledge*](https://sebokwiki.org/wiki/Introduction_to_Systems_Engineering) says a systems engineer “helps ensure the elements of the system fit together to accomplish the objectives of the whole”.

Software developers must apply systems engineering at *two* levels: the systems we build, ***and*** ***the processes we use to build them***. This second level is easy to overlook.

## Three types of parts

Let’s review our options. Each type has strengths and weaknesses:

* **Programs** (conventional software). These follow explicit rules. They’re typically consistent, auditable, fast, and inexpensive to execute. They excel at applying rules, such as validating data or verifying authorizations. However, they’re fragile: they only handle what their developers anticipated.  
* **Humans**. Humans bring intent, judgment, insight, and accountability. We’re good at spotting nonsense. But we’re slow, expensive, and inconsistent. Our skill degrades on dull, repetitive work.  
* **Generative AI** systems (such as large language models). These produce plausible outputs based on input data and learned patterns. They can write code, rewrite text, or convert formats. However, “plausible” isn’t “correct”. AI may fabricate facts, overlook subtle requirements, or introduce vulnerabilities. Current models are unable to reliably distinguish between instructions and data; any malicious input they process may subvert them (aka “prompt injection”). Generative AI systems, including deterministic ones, are sometimes wrong in ways you can’t predict.

## The systems we build

Many applications incorporate AI during operation. Providing clear instructions to an AI can improve its accuracy, but they are *not* a security measure. Telling an AI "don’t do X" is only a suggestion. Assume that AI will occasionally make mistakes or could be manipulated, and put measures in place to limit the damage. When using an AI in a deployed system, implement safeguards such as:

* Give it least privilege, enforced by conventional access controls outside the model.  
* Validate its output with deterministic checks.

## The processes we use to build

Even if your product doesn’t contain AI, its development process normally does today. Your development process is also implemented by a system\! It consists of the same three types of elements, so it *also* requires engineering.

AI was trained on lots of vulnerable code; expect it to write some. AI is useful, but consider it *one* part of your development system. Pair it with traditional programs:

* Compilers, type checkers, linters, and static analysis tools catch whole classes of defects.  
* Test suites and fuzzers check that the code does what it should and doesn’t do what it shouldn’t.  
* Dependency checks confirm that packages exist, are the ones you meant, and don’t have known vulnerabilities.  
* VMs and hooks can prevent the AI from doing things or accessing data it shouldn’t. If you don’t want the AI to write em dashes or to modify a production system, use *programs* to control the AI.

AIs are far more effective, and need far less babysitting, when they’re given constraints, tools, relevant information, and feedback. Program-enforced constraints, including security constraints, make it *easier* to use AI because then the AI doesn’t require constant approvals.

If the programs you need don’t exist, AI can help specify and build them. Don’t just ask an AI to “write the feature” if it’s big; first ask it to write the tests and tools (programs\!) to help perform the job.

A human needs to review important AI results, including those tests and tools. But once they’re right, they keep paying off.

Also: redundancy only helps when failures are independent. If one AI writes the code, the tests, and the review, they can all share the same blind spot.

## Where to put the humans

Human attention is usually the scarcest resource. Don’t waste humans by turning people into rubber stamps for routine AI actions. Automate the low-risk, reversible checks. Put humans where intent, goals, context, judgment, accountability, and irreversible decisions matter. Humans will need to review some things, but ensure the humans aren’t merely rubber stamps.

## Engineer the whole system

AI isn’t magic, and it isn’t useless. It’s a capable component with failure modes we can engineer around, if we actually *do* the engineering.

We at the [OpenSSF](https://openssf.org/) offer lots of lots of guidance, courses, and tools. We have free courses such as [Developing Secure Software (LFD121)](https://training.linuxfoundation.org/training/developing-secure-software-lfd121/), [Secure AI/ML-Driven Software Development (LFEL1012)](https://training.linuxfoundation.org/express-learning/secure-ai-ml-driven-software-development-lfel1012/), and [Understanding the EU Cyber Resilience Act (CRA) (LFEL1001)](https://training.linuxfoundation.org/express-learning/understanding-the-eu-cyber-resilience-act-cra-lfel1001/). We encourage you to check them out\! If you already know how to do this, you might be interested in our upcoming [Secure AI Associate (SAIA) certification](https://training.linuxfoundation.org/certification/secure-ai-associate-saia/). And if you’re interested in working on these or similar efforts, please [join us at the OpenSSF](https://openssf.org/getinvolved/).

## Image

![3D illustration of a team launching a patchwork boat across a creek: a human at the bow points ahead with binoculars, a hovering AI robot holds a giant spoon oar under a rainbow umbrella sail, and a boxy "Code Inspector" robot laser-scans the hull while holding a real wooden paddle.](images/develop-software-were-systems-engineers-now-david-a-wheeler-04z9e/image1.png)

![3D illustration of a team launching a patchwork boat across a creek: a human at the bow points ahead with binoculars, a hovering AI robot holds a giant spoon oar under a rainbow umbrella sail, and a boxy "Code Inspector" robot laser-scans the hull while holding a real wooden paddle.](images/develop-software-were-systems-engineers-now-david-a-wheeler-04z9e/image2.jpg)

3D illustration of a team launching a patchwork boat across a creek: a human at the bow points ahead with binoculars, a hovering AI robot holds a giant spoon oar under a rainbow umbrella sail, and a boxy "Code Inspector" robot laser-scans the hull while holding a real wooden paddle.

## Links

* Systems Engineering Body of Knowledge [https\://sebokwiki.org/wiki/Introduction\_to\_Systems\_Engineering](https://sebokwiki.org/wiki/Introduction_to_Systems_Engineering)  
* [Developing Secure Software (LFD121)](https://training.linuxfoundation.org/training/developing-secure-software-lfd121/)  
* [Secure AI/ML-Driven Software Development (LFEL1012)](https://training.linuxfoundation.org/express-learning/secure-ai-ml-driven-software-development-lfel1012/)  
* [Understanding the EU Cyber Resilience Act (CRA) (LFEL1001)](https://training.linuxfoundation.org/express-learning/understanding-the-eu-cyber-resilience-act-cra-lfel1001/)  
* [OpenSSF](https://openssf.org/)

