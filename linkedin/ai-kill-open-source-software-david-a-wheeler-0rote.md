# AI Will Not Kill Open Source Software

Will Artificial Intelligence (AI) eliminate Open Source Software (OSS)? No, AI will *not* kill OSS. That’s because OSS simplifies development, the OSS community concentrates creativity, OSS concentrates vulnerability-fixing, AI helps OSS, and AI depends on OSS.

# OSS simplifies development by humans and by AI

If you’re using AI, it’s *far* more efficient to generate programs by using OSS instead of rewriting everything from scratch. This approach is more efficient for AI for exactly the same reasons that it’s more efficient for humans. Writing software isn’t simply about typing text. Writing software involves making many interlocking decisions, like a puzzle, to produce instructions that solve a real problem. Much of the problem is figuring out what the problem is in the first place.

Both humans and AIs struggle to maintain software systems when they must develop and maintain all the components. Both humans and AI find it much easier to use existing proven components, glue them together, and only write the code that’s specific for the task. It’s estimated that [78%](https://www.synopsys.com/software-integrity/resources/analyst-reports/open-source-security-risk-analysis.html)\-[90%](https://www.sonatype.com/resources/white-paper-state-of-the-software-supply-chain-2020) of all application code is OSS on average, and [98% of all codebases contain OSS components](https://www.synopsys.com/software-integrity/resources/analyst-reports/open-source-security-risk-analysis.html%20). Using OSS for development is the economical way to build software today, for both humans and AI.

I think we’re going to see an explosion of AI-generated specialized software. That specialized software will reuse existing OSS components where practical and then craft whatever is specifically needed for the task. That is going to *empower* people, since they can create small programs using many OSS components that do exactly what *they* need. In many situations, these specialized programs will be a much better fit than a megaprogram that does millions of things but not exactly what its user needs. Instead of eliminating OSS, we’ll end up with even *more* applications that depend on OSS.

# OSS community concentrates creativity

AI can be good at synthesizing typical approaches and finding local optimizations, but it’s fundamentally limited in its ability to generate novel solutions or handling the nuances of human use cases. Modern AI is guided by existing approaches.

In contrast, the collective power of an OSS community can concentrate a level of creativity and practical intelligence that no single organization or AI model can match. When many humans use a shared component in vastly different ways, they can identify issues and contribute improvements. Their unique problem domains and needs can collectively allow the software to evolve with smarter, more elegant approaches, address special and unexpected edge cases, and discover optimal patterns (including architectural approaches) that would not be apparent to a system trained only on historical data. Pooling these diverse perspectives often helps OSS become robust and better adapted for the real world.

# OSS concentrates vulnerability-fixing

AI is getting better at writing code. However, AI generates vulnerable code, since it was trained on vulnerable code. You can ask the AI system to find vulnerabilities in what it wrong, but there’s no guarantee that an AI system will *find* all the vulnerabilities in the code it writes.

It *is* true that AI is getting much better at finding vulnerabilities in code. Attackers are using AI tools to find vulnerabilities, even in existing programs. As a result, developers *must* use AI to find vulnerabilities before attackers find them.If you want software to be secure, you need to invest significant computing power in AI to analyze the code for vulnerabilities. [Application cybersecurity is starting to look more like proof of work](https://www.dbreunig.com/2026/04/14/cybersecurity-is-proof-of-work-now.html).

This new requirement to use AI to search for vulnerabilities during software development makes OSS even *more* important. Every different organization could, in theory, redevelop its own components and find their vulnerabilities using AI. However, few organizations could reasonably compete with the number of tokens that an aggregate of many organizations can assemble when analyzing some shared OSS. [Like all metaphors, the “proof of work” metaphor has limits](https://www.penligent.ai/hackinglabs/cybersecurity-is-proof-of-work-now/). “Security is not only brute-force search. It is also design, defaults, verification, provenance, and organizational honesty about what counts as proof”. There is good news, though: no one program is infinite, and there is always a *finite* set of vulnerabilities in some software. As the vulnerabilities are found and fixed, the software rapidly becomes far more difficult to attack. To get there, we simply need to concentrate resources on the software we use.

Widespread review, by AI and humans, with a variety of approaches and use cases, increases the security of that software. Advantage: OSS.

# AI helps OSS

More broadly, AI helps develop OSS. AI doesn’t always produce the right answer, but having a tool to review software, write draft improvements, and answer questions can greatly help develop the OSS itself as well. Many developers have talked to “rubber ducks” to help them think things through; AIs are far more capable as tools for discussing ideas and implementing approaches. OSS developers have limited time and resources. Current AI isn’t adequate to *replace* humans, but AI can be a great assistant to help them.

# AI depends on OSS

AI depends on OSS. Many OSS components are vital to AI systems today. For example, [PyTorch](https://pytorch.org/) is a popular OSS framework for building, training, and using artificial neural networks. [NumPy](https://numpy.org/doc/stable/index.html#) is an OSS library for scientific computing and high-performance numerical calculations; modern AI using machine learning (ML) relies on such calculations. There are *many* more examples. AI doesn’t eliminate OSS; AI *depends* on OSS.

# Conclusion

Software development will change in the years ahead, including how OSS is developed. Trends such as the rise of AI, the push toward post-quantum cryptography, and the EU Cyber Resilience Act (CRA) will all change the software landscape in critical ways. However, none of these will eliminate OSS, or the need to secure OSS. We can prepare for the future by improving OSS security today.

I’m part of the [Open Source Security Foundation (OpenSSF)](https://openssf.org/). We’re working to improve OSS security. For example, I led development of the free courses [Developing Secure Software (LFD121)](https://training.linuxfoundation.org/training/developing-secure-software-lfd121/), [Secure AI/ML-Driven Software Development (LFEL1012)](https://training.linuxfoundation.org/express-learning/secure-ai-ml-driven-software-development-lfel1012/), and [Understanding the EU Cyber Resilience Act (CRA) (LFEL1001)](https://training.linuxfoundation.org/express-learning/understanding-the-eu-cyber-resilience-act-cra-lfel1001/). I also maintain the [OpenSSF Best Practices Badge Program](https://www.bestpractices.dev). Please check out our resources or join us to help create that better world.