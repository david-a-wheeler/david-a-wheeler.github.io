# Can AI Make Formal Methods Practical? Experiments with the Linux Kernel

AI systems have become good at mathematical proofs. Can AI *economically* prove claims about *programs*?

**Yes, at least sometimes**. I just performed some experiments showing AI *can* use formal methods to economically prove claims about real-world programs, *without* humans creating specifications or proofs. Warning: My experiments were limited to checking a few *small* Linux kernel functions for sequential correctness. Still, they suggest AI *can* make formal methods more practical.

## Understanding program proofs

*Formal methods* start with a formal *specification* stating unambiguously what the code must do. Their *real* power emerges if you mathematically prove that the program (or a model of it) *always* meets that specification.

Formal methods date back to the 1960s, with limited successes such as the [seL4 operating system kernel](https://sel4.systems/). Their main barrier is astronomical cost. The initial seL4 kernel and proofs took [about 22 person-years](https://sel4.systems/Research/pdfs/comprehensive-formal-verification-os-microkernel.pdf) to produce [9,300 lines of code](https://www.sigops.org/s/conferences/sosp/2009/papers/klein-sosp09.pdf); the Linux kernel has *tens of millions*.

The cost is due to automated tools being able to prove many but *not* all claims. Human experts *can* handle the rest using hints or interactive proof assistants, but that’s costly. That requires rare expertise and is time-consuming.

## The experiment

I tried proving two small functions in Linux 7.3.7: `hex_to_bin()` / `hex2bin()` (hex text to bytes) and `int_sqrt()` (integer square root). Proving even trivial functions typically requires significant human effort.

I used only open source software (OSS) formal methods tools, because many OSS projects would reject dependencies on closed tools. I [chose](https://github.com/david-a-wheeler/kernel-formal/blob/main/formal-methods-tools.md) Why3, Frama-C+WP (for C), interactive prover Rocq, and automated provers CVC5, Z3, and the OSS version of alt-ergo.  I knew these supported unbounded loops and could handle Rust and C. The AI was Claude Code with Opus 5.5. I deliberately restricted my role to reviewing specifications and guiding the process, writing zero proofs myself.

### Step 1: Install tools

AI helped me install tools and resolve their problems. WP included Rocq definitions for bitwise operations (e.g., `&`, `|`, `<<`) that were incompatible with recent software releases. Claude Code fixed them by generating a deterministic script (proving 73 definitions) and directly proving the remaining 15\. We also addressed architectural assumptions in E-ACSL (we used ARM, not x86). To verify the setup, we successfully re-proved `memchr()` on unmodified code.

**Lesson:** AI helps implement formal tools by resolving environment and compatibility issues.

### Step 2: Have AI draft the specification

A proof merely shows that the code implements its specification. We need a good spec, preferably one validated by humans.

Writing specifications is difficult; AI accelerated it. Be sure to tell the AI that the code may have bugs. Claude Code drafted specs in ACSL, self-reviewed them, and tested them (across synthetic bugs and millions of inputs) before human review.

**Lesson:** AI can draft specifications from existing code, documentation, and tests for human review, greatly lowering the barrier to spec creation.

### Step 3: Use only automated tools

Why3 generated goals to prove specification compliance: 71 for `hex2bin()`/`hex_to_bin()` and 22 for `int_sqrt()`. Automated tools solved 51/71 and 19/22 (75% total). That’s good, but incomplete proofs are not proofs. We want *100%*.

### Step 4: Have AI write loop invariants and hints

Formal methods require *loop invariants* to reason about loops. These are often difficult for humans to write. Claude Code generated them, changing solved goals to 90/92 and 28/32 (95% total). Note that adding invariants added more goals to prove.

### Step 5: The hard part, and a detour

The remaining goals involved bitwise logic and nonlinear arithmetic, where many automated provers struggle. WP doesn't directly expose bit shifts, making `(hi << 4) | lo` hard to equate with `hi * 16 + lo` when lo is in the range 0..15. Previous efforts like [VerKer](https://github.com/evdenis/verker) ([paper](https://arxiv.org/abs/1809.00626)) modified kernel source code to remove such expressions.

The AI first tried using Rocq. That worked for one goal. However, it kept failing at another goal, and the AI suggested focusing on a general helper fact first. I agreed and recommended generally breaking the problem into smaller pieces. The AI added small assertions within the loop and a few general lemmas, dividing some goals into multiple simpler goals. The automated tools then proved nearly everything. A few small facts remained, which AI easily proved using Rocq.

**Result: All goals proved with *zero* human-written proofs.** All goals, 97/97 and 50/50 (100% total), were machine-verified on *unchanged* kernel code. The proofs confirmed the code met these specs.

After my main experiment, this process found and fixed a bug in `ihex_validate_fw()`. That’s its own story; this process can *work*.

**Lesson:** AI can sometimes prove the rest. Consider maximizing the use of automated provers via AI-generated hints, invariants, and assertions, using interactive provers as a last resort.

### Step 6: Make it repeatable

Proof repeatability is vital. A single command re-verifies the entire suite in \~35 minutes on a 2-CPU VM.

## Can you trust an AI-written proof?

AI outputs are fallible, but deterministic verifiers independently validate every proof step proposed by the AI. Automated checks also prevented cheating by validating code identity, prohibiting unproven axioms or admitted claims, limiting each proof to approved axioms, and verifying that preconditions aren’t contradictory. Trust relies only on typical formal assumptions, e.g., correct specifications, verification tools, hardware, and declared primitives.

## Caveats

This limited experiment targeted a few small functions to test feasibility. The process took \~2.5 hours of wall-clock time plus \~1.5 hours fixing WP Rocq definitions. Crucially, these tools currently cover only *sequential* logic; kernels rely heavily on concurrency. Scalable concurrent verification is an active research area (e.g., [seL4 is verified only for single-core](https://trustworthy.systems/publications/papers/Heiser_26.pdf)).

Still, verifying sequential blocks is *useful*. This might eliminate entire defect *classes* (e.g., memory safety violations) in small, non-concurrent functions.

## So what?

These experiments (and [others](https://www.imperialviolet.org/2026/11/15/proofauto2.html)) suggest formal methods costs have dropped, because AI can draft specifications and complete proof reasoning. See the full [experimental results](https://github.com/david-a-wheeler/kernel-formal) online.

This isn’t a commitment to formally prove the Linux kernel. It’s a proactive exploration of what AI *may* make possible. We don’t know how well this will scale, which tools to use (and when), how to integrate this into repositories (which artifacts go where?), or what to focus on. E.g., [\&Atlas](https://atlas.andtruth.com/) is using formal methods on C not to verify correctness, but to verify memory safety and the absence of undefined behavior.

AI makes formal methods worth reconsidering. It’s not *easy*, but AI may make it practical, at least sometimes. I’d like to see how far formal methods can go.

I work at [OpenSSF](https://openssf.org/) on improving open source security. Check out our [courses](https://openssf.org/training/) and [guides](https://openssf.org/resources/guides/)\!

![](images/can-ai-make-formal-methods-practical-experiments-linux-wheeler-hghze/image1.jpg)  
Perhaps someday programs like the Linux kernel will be protected by mathematics
