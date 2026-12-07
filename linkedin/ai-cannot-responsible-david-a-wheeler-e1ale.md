# An AI Cannot Be Responsible

Who's *responsible* when an artificial intelligence (AI) system fails? Is it the AI?

**No**. An AI system cannot be *responsible* for *anything*. It can be an *intermediate cause*, just like a broken saw or an aggressive dog can lead to damage. But current AI doesn't have moral agency or legal obligations. Current AI generates likely outputs given its inputs. Only humans and the legal organizations they create can be *responsible*. Here I’ll focus on how this premise affects software development.

## AI solutionism vs. the AI Luddites

There are currently two polarized extremes:

1. **AI solutionism (AI extremism):** The delusion that *everything* must be done by AI, merely because it’s AI. AI solutionists demand the use of AI even when it’s ineffective, inappropriate, or insecure. They may emphasize “tokenmaxxing” instead of maximizing value or managing risk. Their sole “solution” for AI limitations is always to "AI harder". If AI does something badly, they simply [add more AI](https://www.youtube.com/watch?v=3TNpOD6bov8).  
2. **AI Luddism:** The reactionary belief that AI and its results must *never* be used at all. AI Luddites ignore all AI-generated results, [even vulnerability reports](https://blogs.gnome.org/mcatanzaro/2026/06/08/please-do-not-ban-ai-assisted-issue-reports/). Attackers are *already* using AI to find and exploit vulnerabilities. Defenders who maintain ideological purity by blindfolding themselves are letting attackers win.

I disagree with both extremes. AI is a *tool*. We must determine when and how to use AI appropriately. It’s reasonable to discuss the impact of AI (or any other technology) on people, and how to maximize its positive impacts over negative ones, but that’s different from *always* or *never* using AI. In addition, AI is improving over time, so its appropriateness *will* change. AI is fallible, so we must constrain this fallible tool. When you treat AI as a *tool*, not a deity nor a demon, responsibility snaps into focus.

If my dog destroys my neighbor's flowers, I don't send her to negotiate. I pay for the flowers and find better ways to constrain her. If you deploy an AI in the real world, you're holding the leash.

## Mistakes vs. negligence

In engineering and everyday life, mistakes happen, and that is *not* always negligence. Cornell Law School explains that in the US, [negligence](https://www.law.cornell.edu/wex/negligence) is the “failure to behave with the level of care that a reasonable person would have exercised under the same circumstances” (by action or inaction). If you’re following a reasonable level of care, it’s *not* negligence.

Intent matters, too. The Internet was briefly shut down in 1988 by a [worm created by Robert Morris, Jr.](https://www.fbi.gov/history/cases-and-criminals/morris-worm) He *had* intentionally released it, but he *hadn’t* intended for it to go out of control the way it did. He *was* convicted of breaking the law, but he *didn’t* receive jail time. Instead, he received a fine, probation, and some community service hours.

If you *negligently* cause serious damages, civil suits could follow. That should simply spur you to take a reasonable level of care.

## Sorting out the humans

Which human is responsible? That depends, and sometimes there are multiple parties. Simply stating an opinion, or releasing some non-profit open source software (OSS), shouldn’t make someone responsible. In fact, releasing non-profit OSS is a kind of speech.

Some factors *do* seem especially important in determining someone's responsibility. For example:

* Did the person or company intend to make money with it? If so, they’re more likely to be responsible. The EU Cyber Resilience Act (CRA) focuses on this.  
* Did the person or company intentionally deceive or misrepresent information? That may constitute fraud, which is a crime.  
* Did the person or company demonstrate recklessness or something similar? We have laws about negligence.

I’m not a lawyer, and this is *not* legal advice. My point is that this is *not* a new problem\! Society *already* assigns responsibility, especially through the courts.

## How to actually use AI

AI tools can be remarkably useful. Use AI, but use it appropriately. I suggest:

1. **Keep a human in the loop for important decisions.** If an incorrect answer can cause financial ruin, physical injury, or a security breach, AI shouldn't make the decision.  
2. **Contain it.** Limit damage, e.g., by running agents in virtual machines (VMs). Give it only limited privileges for action (e.g., tokens that can only read). Limit the data it can read. Have a non-bypassable “gate” where a human must approve the next step. Have an “off” switch.  
3. **Never trust unverified output.** Do not assume AI is perfect. Treat code, text, or data from an AI system as untrusted. It can implement a lot of functionality, but it’s been trained on vulnerable code and often introduces vulnerabilities. It may interpret any input it reads as a command. Run security scanners and conduct human reviews. Ask an AI to look for vulnerabilities, too; it won’t necessarily find them all, but it can help.

I work at the [OpenSSF](https://openssf.org/); we have [guides](https://openssf.org/resources/guides/) and [courses](https://openssf.org/training/) that can help. Please check us out\!

## The bottom line

By all means, use AI to build better software and solve real-world problems. But if you use AI, you own the outcome.

![A 3D illustration of a man in glasses sitting on a yard bench, smiling at his smartphone while ignoring his robotic dog. Beside the bench sits an empty high-tech pet bed and bowl, while across a broken white picket fence, the robotic dog (representing AI) happily digs up a neighbor's flower bed, sending dirt and red and yellow flowers flying.](images/ai-cannot-responsible-david-a-wheeler-e1ale/image1.png)

You’re responsible for what your AI does (here, an AI dog is rummaging a neighbor's flowers)

A 3D illustration of a man in glasses sitting on a yard bench, smiling at his smartphone while ignoring his robotic dog. Beside the bench sits an empty high-tech pet bed and bowl, while across a broken white picket fence, the robotic dog (representing AI) happily digs up a neighbor's flower bed, sending dirt and red and yellow flowers flying.

# URLS:

Definition of negligence: https\://www\.law.cornell.edu/wex/negligence

Morris Worm outcome: https\://www\.fbi.gov/history/cases-and-criminals/morris-worm
