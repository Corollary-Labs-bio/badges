# Run on Corollary badges

A badge for your README, model card or paper page that opens your model on [Corollary](https://corollary-labs.com/?utm_source=github&utm_medium=badges), where anyone can run it in the browser with no GPU and nothing to install.

[![Run on Corollary](https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/run-on-corollary.svg)](https://corollary-labs.com/models/esmfold2?utm_source=github&utm_medium=badge)
&nbsp;
[![Run on Corollary](https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/run-on-corollary-light.svg)](https://corollary-labs.com/models/esmfold2?utm_source=github&utm_medium=badge)
&nbsp;
[![Run on Corollary](https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/run-on-corollary-blue.svg)](https://corollary-labs.com/models/esmfold2?utm_source=github&utm_medium=badge)
&nbsp;
[![Ask Corollary](https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/ask-corollary.svg)](https://corollary-labs.com/agent?utm_source=github&utm_medium=badge)

## Add one

Find your model in the [table below](#models-that-run-online) and copy its line, or write it yourself. The model id is the last part of its page URL on Corollary:

**Markdown**

```markdown
[![Run on Corollary](https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/run-on-corollary.svg)](https://corollary-labs.com/models/<model id>)
```

**HTML**, for a Hugging Face model card or a project page

```html
<a href="https://corollary-labs.com/models/<model id>">
  <img src="https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/run-on-corollary.svg" alt="Run on Corollary" height="28">
</a>
```

**reStructuredText**

```rst
.. image:: https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/run-on-corollary.svg
   :target: https://corollary-labs.com/models/<model id>
   :alt: Run on Corollary
```

## The badges

| Badge | File | For |
|---|---|---|
| ![Run on Corollary](https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/run-on-corollary.svg) | `run-on-corollary.svg` | Any background |
| ![Run on Corollary](https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/run-on-corollary-light.svg) | `run-on-corollary-light.svg` | Light pages, next to other outlined badges |
| ![Run on Corollary](https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/run-on-corollary-blue.svg) | `run-on-corollary-blue.svg` | When it should stand out |
| ![Ask Corollary](https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main/ask-corollary.svg) | `ask-corollary.svg` | A link to the research agent, for a method or a dataset rather than a model |

## What the link opens

A page for the model that says what it does, how it works, its limits, how to cite it and what its licence allows, with a Run panel beside it. A visitor can try it free; the page also shows the request that runs the same model from the [API](https://corollary-labs.com/developers).

Corollary credits the model's authors on that page and links back to the repository and the paper. If something there is wrong, or you would rather your model were not listed, [open an issue](https://github.com/Corollary-Labs-bio/badges/issues/new) and we will fix or remove it.

## Is your model not on Corollary yet?

If it is open and has a licence that allows it to be hosted, [suggest it](https://github.com/Corollary-Labs-bio/awesome-ai-for-science/issues/new/choose) with a link to the repository or model card.

## Models that run online

{{COUNT}} models, A to Z. The list is rebuilt from the catalogue each week; the full catalogue, by task and with licences, is [awesome-ai-for-science](https://github.com/Corollary-Labs-bio/awesome-ai-for-science).

| Model | Markdown |
|---|---|
{{ROWS}}

---

Corollary is a non-commercial research demonstrator, free to use. The badges are free to use to link to Corollary; the Corollary name and mark remain Kernel Science SRL's. The build script is under the MIT licence.
