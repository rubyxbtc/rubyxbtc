<img src="./jakarta.jpg" width="100%" alt="An evening at the keyboard, overlooking Jakarta and Monas">

<h1 align="center">Hi, I’m Langit <img src="./wave.gif" width="36" height="36" alt="👋"></h1>

<p align="center">
  <strong>Backend development &amp; applied AI</strong><br>
  Jakarta, Indonesia · UTC+7
</p>

<p align="center">
  <a href="https://github.com/rubyxbtc?tab=repositories">Repositories</a> &nbsp;·&nbsp;
  <a href="https://github.com/search?q=author%3Arubyxbtc+is%3Apr&amp;type=pullrequests">Pull requests</a> &nbsp;·&nbsp;
  <a href="https://github.com/SWE-agent/mini-swe-agent/pull/1075">Featured work</a>
</p>

I build the backend systems that connect AI models to applications. One question I keep coming back to is where the time goes between a user making a request and seeing a useful result.

## <img src="./spark.gif" width="29" height="29" alt=""> Open source

### [Timing an AI agent, one step at a time](https://github.com/SWE-agent/mini-swe-agent/pull/1075)

`Python` &nbsp; `Performance profiling` &nbsp; `mini-swe-agent`

When an agent takes about 13 seconds to finish a step, it’s easy to blame the model. In the example below, the model answers in under a second. The commands take most of the time.

<img src="./timing.svg" width="100%" alt="Illustrative timing for one step. The model query takes 0.8 seconds and actions take 12.4 seconds.">

My proposed cookbook example saves both timings in the agent’s run history. That makes it possible to find slow steps after a run finishes.

<details>
<summary><strong>How the timing works</strong></summary>

The example subclasses <code>DefaultAgent</code> and uses Python’s <code>perf_counter()</code> to measure elapsed time. Each returned assistant message gets two fields.

- `query_seconds` measures the model query.
- `actions_seconds` includes all actions in that step and the work of formatting their results.

The final step is easy to miss. The environment can raise `Submitted` to end the run, so the example saves the action time in a `finally` block.

[View the code changes](https://github.com/SWE-agent/mini-swe-agent/pull/1075/files)

</details>

## What I work on

| Area | Questions I care about |
| --- | --- |
| **Backend performance** | Which database query, network call, or background job makes a request slow? |
| **System design** | If a service times out halfway through a request, can we retry without doing the same work twice? |
| **Applied AI** | When should an application use a model, run a predictable function, or ask the user for more context? |

## Let’s talk

If you’re working on agent performance or backend reliability, I’d love to compare notes. For feedback on the timing example, [join the discussion on PR #1075](https://github.com/SWE-agent/mini-swe-agent/pull/1075).
