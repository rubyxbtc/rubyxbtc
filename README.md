<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./art/dusk.jpg">
  <img src="./art/dusk.gif" width="100%" alt="Langit Tahta Widodo, @rubyxbtc. Backend development and applied AI in Jakarta, Indonesia.">
</picture>

English (US) · [Bahasa Indonesia](https://github.com/rubyxbtc/rubyxbtc/blob/main/README.id.md)

I’m Langit, a backend developer in Jakarta. I work mostly in Python and TypeScript. Lately I’ve been looking at the time between clicking Send and seeing the first few words of a model’s reply.

**Work and collaboration** · [elangblogwp@gmail.com](mailto:elangblogwp@gmail.com)

## <picture><source media="(prefers-reduced-motion: reduce)" srcset="./art/pulse.png"><img src="./art/pulse.gif" width="30" height="30" align="absmiddle" alt=""></picture> [SpanPic](https://github.com/rubyxbtc/spanpic)

[![SpanPic](https://rubyxbtc.github.io/spanpic/cover.jpg)](https://github.com/rubyxbtc/spanpic)

**[Try the comparison](https://rubyxbtc.github.io/spanpic/lab.html?lang=en-US#review)** · [Open workbench](https://rubyxbtc.github.io/spanpic/lab.html?lang=en-US) · [Downloads](https://github.com/rubyxbtc/spanpic/releases/latest) · [Guide](https://rubyxbtc.github.io/spanpic/docs.html?lang=en-US)

I built SpanPic to answer a question that comes up in code review. If a request got faster, which part actually changed? Sometimes two calls just started running at the same time. You can [move one call yourself](https://rubyxbtc.github.io/spanpic/?lang=en-US) and watch the total drop by 360 ms in the sample.

The same project now includes a folder scanner and a way to compare test runs. I like keeping the failure count next to the timing. A faster run means very little if it skipped half the work.

<details>
<summary>Watch the two calls overlap</summary>

<picture><source media="(prefers-reduced-motion: reduce)" srcset="./art/compare.png"><img src="./art/compare.gif" width="100%" alt="1,040 ms → 680 ms"></picture>

</details>

## <picture><source media="(prefers-reduced-motion: reduce)" srcset="./art/branch.png"><img src="./art/branch.gif" width="30" height="30" align="absmiddle" alt=""></picture> Other open source work

I proposed a [timing example for mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent/pull/1075) that separates model time from command execution. The last command was easy to miss because the environment can end a run by raising an exception. Recording the duration in a `finally` block keeps that last measurement.

## <picture><source media="(prefers-reduced-motion: reduce)" srcset="./art/shell.png"><img src="./art/shell.gif" width="30" height="30" align="absmiddle" alt=""></picture> On my desk

Python, FastAPI, asyncio, Node.js, TypeScript, Playwright, GitHub Actions.

<details>
<summary>GitHub activity and languages</summary>

<img src="./activity.svg" width="100%" alt="Contribution calendar, current streak and top languages in my public repositories, excluding forks from repository totals.">

[How the chart is built](./activity.py)

</details>

<p align="center">
  <picture><source media="(prefers-reduced-motion: reduce)" srcset="./art/bloom.png"><img src="./art/bloom.gif" width="28" height="28" align="absmiddle" alt=""></picture>
  &nbsp; <a href="https://github.com/rubyxbtc?tab=repositories">Repositories</a>
  &nbsp; · &nbsp; <a href="https://github.com/search?q=is%3Apr+author%3Arubyxbtc&amp;type=pullrequests">Pull requests</a>
  &nbsp; · &nbsp; <a href="https://github.com/rubyxbtc/spanpic/discussions">Discuss SpanPic</a>
</p>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./art/midnight.jpg">
  <img src="./art/midnight.gif" width="100%" alt="Jakarta after sunset. A cat sleeps beside a closed laptop overlooking Monas.">
</picture>
