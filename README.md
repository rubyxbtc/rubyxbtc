<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./art/dusk.jpg">
  <img src="./art/dusk.gif" width="100%" alt="Langit Tahta Widodo, @rubyxbtc. Backend development and applied AI in Jakarta, Indonesia.">
</picture>

English (US) · [Bahasa Indonesia](https://github.com/rubyxbtc/rubyxbtc/blob/main/README.id.md)

I’m Langit Tahta Widodo, a backend developer in Jakarta. I work with Python and TypeScript on APIs and applications that use language models.

One question I keep coming back to is how long someone waits for the first word of a reply. A single request time hides quite a bit of work, from looking up context to waiting for the model.

**Work and collaboration** · [elangblogwp@gmail.com](mailto:elangblogwp@gmail.com)

## [SpanPic](https://github.com/rubyxbtc/spanpic)

[![SpanPic request timings](https://rubyxbtc.github.io/spanpic/cover.jpg)](https://rubyxbtc.github.io/spanpic/?lang=en-US)

I built SpanPic to see where that time goes. Open a trace in your browser and follow a request across calls. If two calls overlap, you can see why adding their durations gives a different answer from the time you waited.

I also use the workbench to compare test runs. When a patch looks faster, the first thing I check is whether the same tests ran.

[Try SpanPic](https://rubyxbtc.github.io/spanpic/?lang=en-US) · [Compare tests](https://rubyxbtc.github.io/spanpic/lab.html?lang=en-US#review) · [Guide](https://rubyxbtc.github.io/spanpic/docs.html?lang=en-US) · [Downloads](https://github.com/rubyxbtc/spanpic/releases/latest)

## A timing example for mini-swe-agent

In [this pull request](https://github.com/SWE-agent/mini-swe-agent/pull/1075), I proposed measuring model calls and command execution separately. The last command can end the run by raising an exception. A small `finally` block keeps its timing in the report even then.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./art/midnight.jpg">
  <img src="./art/midnight.gif" width="100%" alt="Jakarta after sunset. A cat sleeps beside a closed laptop overlooking Monas.">
</picture>
