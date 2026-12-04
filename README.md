<img src="./jakarta.jpg" width="100%" alt="An evening at the keyboard overlooking Jakarta">

<img src="./intro.svg" width="100%" alt="Langit Tahta Widodo">

<p align="center">Backend development and applied AI · Jakarta, Indonesia</p>

<img src="./wave.gif" width="25" alt="👋"> Hi, I’m Langit. I write Python backends and work on applications that call language models. When a request feels slow, I like to see the order things happened in. A log full of durations makes that surprisingly hard.

## [SpanPic](https://github.com/rubyxbtc/spanpic) <img src="./spark.gif" width="24" alt="">

I built SpanPic to put that picture directly in a code review. Wrap the parts of a request you care about, run it once, and open the HTML file. You can send someone the whole report or just the chart.

[<img src="./search.png" width="100%" alt="Simulated search request. Fetching orders and inventory together cuts elapsed time from 1,040 to 680 ms.">](https://rubyxbtc.github.io/spanpic/)

In this example, neither call got faster. Starting inventory earlier saved the entire 360 ms it used to add to the request.

**[Try the playground](https://rubyxbtc.github.io/spanpic/)** · [Python guide](https://rubyxbtc.github.io/spanpic/docs.html) · [Latest release](https://github.com/rubyxbtc/spanpic/releases/latest)

## Where does an agent spend its time?

In [mini-swe-agent PR #1075](https://github.com/SWE-agent/mini-swe-agent/pull/1075), I proposed a cookbook example that records how long the model takes to reply and how long the resulting commands take to run.

<img src="./timing.svg" width="100%" alt="Illustrative agent step with 0.8 seconds in the model and 12.4 seconds running actions">

One detail worth a look in [the patch](https://github.com/SWE-agent/mini-swe-agent/pull/1075/files) is the final step. The environment can finish the run by raising an exception, so the timer needs to stop in a `finally` block.

## Tools I use

<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="21" alt=""> **Python** for request handling, asyncio, FastAPI and ASGI middleware.

<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg" width="21" alt=""> **JavaScript, HTML and CSS** for interactive reports, with Canvas for image exports.

<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg" width="21" alt=""> **Git and GitHub Actions** for reviews, tests and packaging.

<details>
<summary>Public activity and languages</summary>

<img src="./activity.svg" width="100%" alt="Dated contribution calendar, streak and languages across original public repositories">

[How the chart is calculated](./activity.py) · [All repositories](https://github.com/rubyxbtc?tab=repositories) · [Pull requests](https://github.com/search?q=is%3Apr+author%3Arubyxbtc&type=pullrequests)

</details>

If you’ve got a timing diagram that’s hard to explain, [show me a small example](https://github.com/rubyxbtc/spanpic/issues/new/choose). Made-up labels and timings are fine.

<img src="./night.jpg" width="100%" alt="A sleeping cat by the window, with the Jakarta skyline in the distance">
