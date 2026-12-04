<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./art/dusk.jpg">
  <img src="./art/dusk.gif" width="100%" alt="Langit Tahta Widodo, @rubyxbtc. Backend development and applied AI in Jakarta, Indonesia.">
</picture>

**English (US)** · [Bahasa Indonesia](https://github.com/rubyxbtc/rubyxbtc/blob/main/README.id.md)

I’m Langit, a backend developer in Jakarta. I mostly work in Python and TypeScript. A question I keep coming back to when building apps with language models is how much time a user spends waiting for the first useful response.

**Work and collaboration** · [elangblogwp@gmail.com](mailto:elangblogwp@gmail.com)

## <picture><source media="(prefers-reduced-motion: reduce)" srcset="./art/pulse.png"><img src="./art/pulse.gif" width="30" height="30" align="absmiddle" alt=""></picture> [SpanPic](https://github.com/rubyxbtc/spanpic)

**[Try the demo](https://rubyxbtc.github.io/spanpic/?lang=en-US)** · [Compare model calls](https://rubyxbtc.github.io/spanpic/?lang=en-US&example=ai) · [Guide](https://rubyxbtc.github.io/spanpic/docs.html?lang=en-US) · [Downloads](https://github.com/rubyxbtc/spanpic/releases/latest)

I built [SpanPic](https://github.com/rubyxbtc/spanpic) so I could put two runs side by side in a code review. In the example below, the stock lookup takes 360 ms in both runs. Just starting it alongside the orders request cuts the wait from 1,040 to 680 ms. The timings are simulated.

<a href="https://rubyxbtc.github.io/spanpic/?lang=en-US">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./art/compare.png">
    <img src="./art/compare.gif" width="100%" alt="Simulated request. Fetching orders and stock together reduces elapsed time from 1,040 to 680 milliseconds.">
  </picture>
</a>

For model calls, I use the same timeline to check retries, tokens and cost. You can open the report offline or copy a short summary for a coding assistant.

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
