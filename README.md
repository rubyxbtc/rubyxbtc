<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./art/dusk.jpg">
  <img src="./art/dusk.gif" width="100%" alt="Langit Tahta Widodo, @rubyxbtc. Backend development and applied AI in Jakarta, Indonesia.">
</picture>

I’m Langit. I write Python backends and work on applications that call language models. Lately I’ve been looking at where requests spend their time, especially when several calls run at once.

## <picture><source media="(prefers-reduced-motion: reduce)" srcset="./art/pulse.png"><img src="./art/pulse.gif" width="30" height="30" align="absmiddle" alt=""></picture> SpanPic

I built [SpanPic](https://github.com/rubyxbtc/spanpic) to show how a request spends its time. Wrap a few blocks of Python, run the code, and open the timeline in a browser. The report works offline. I can drop the chart straight into a pull request.

<a href="https://rubyxbtc.github.io/spanpic/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./art/compare.png">
    <img src="./art/compare.gif" width="100%" alt="Simulated request. Fetching orders and stock together reduces elapsed time from 1,040 to 680 milliseconds.">
  </picture>
</a>

In this example, the stock lookup takes 360 ms either way. Starting it earlier saves the full 360 ms. Once the calls overlap, even an instant stock lookup would still leave us waiting for orders.

**[Try the demo](https://rubyxbtc.github.io/spanpic/)** &nbsp; · &nbsp; [Python guide](https://rubyxbtc.github.io/spanpic/docs.html) &nbsp; · &nbsp; [Latest release](https://github.com/rubyxbtc/spanpic/releases/latest)

## <picture><source media="(prefers-reduced-motion: reduce)" srcset="./art/branch.png"><img src="./art/branch.gif" width="30" height="30" align="absmiddle" alt=""></picture> Open source

**[Timing model calls and actions in mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent/pull/1075)**

I proposed a cookbook example that records how long an agent waits for the model and how long it spends running commands. The tricky part was the last step. The environment can end a run by raising an exception, so I [save the action time in a `finally` block](https://github.com/SWE-agent/mini-swe-agent/pull/1075/files).

## <picture><source media="(prefers-reduced-motion: reduce)" srcset="./art/shell.png"><img src="./art/shell.gif" width="30" height="30" align="absmiddle" alt=""></picture> Tools I use

| Work | Tools |
| --- | --- |
| APIs and concurrent requests | Python, FastAPI, ASGI, asyncio |
| Interactive reports | JavaScript, Canvas, HTML, CSS |
| Testing and releases | unittest, Playwright, Git, GitHub Actions |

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
