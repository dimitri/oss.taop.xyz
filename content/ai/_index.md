---
title: "Funded Maintenance in the Age of AI"
slug: ai
description: "AI tools made writing code cheap. They did not make reproducing a bug, reviewing a change, triaging a security report or answering for a release any cheaper. What funding pays for, and the AI policy for pgloader, pgcopydb, pg_auto_failover and pgextwlist."
---

<section class="section section_hero_dark">
  <div class="wrapper">
    <div class="content">
      <p class="hero-kicker">AI and open source maintenance</p>
      <h1>AI Writes the Patch.<br>Someone Still Answers for the Release.</h1>
      <p class="subtitle">Typing code got cheaper. Judging it, and standing behind it, did not.</p>
      <p>I use AI coding tools on these projects, like most maintainers now. They make drafting faster. They do not reproduce your production issue, decide what a project should and should not do, triage a security report, test against the next PostgreSQL major version, or answer for a release. That work is what funding pays for, and it matters more as the volume of code goes up.</p>
      <div class="buttons">
        <a href="/#pricing" class="btn btn-primary">See Pricing &amp; Tiers</a>
        <a href="/how-it-works/" class="btn btn-secondary">How Funded Maintenance Works</a>
      </div>
    </div>
  </div>
</section>
<section class="section section_ai">
  <div class="wrapper">
    <div class="content ai-article">
      <h2 class="h-lead"><i class="fa-solid fa-hand-holding-dollar section-icon"></i>Yes, there is a tool bill. It is a maintenance cost.</h2>
      <p class="subtitle">And it belongs to the people who benefit from the maintenance</p>
      <p>The objection goes like this: code is nearly free to generate now, so what exactly is being paid for, tokens? Part of a membership does pay for the tools the work is done with, the same way it pays for CI runners, test machines and the PostgreSQL major versions I need to build against. That is a cost of maintaining software in production use, and someone has to carry it. The people who run these tools in production are the ones who benefit directly, so they are the natural ones to carry it.</p>
      <p>But the tool bill is the small part. The expensive part was never the typing.</p>
      <h2 class="h-lead"><i class="fa-solid fa-magnifying-glass section-icon"></i>What your membership pays for</h2>
      <p class="subtitle">The parts of maintenance an assistant does not do for me</p>
      <div class="list-divided">
        <div class="list-divided-item">
          <i class="fa-solid fa-bug"></i>
          <div>
            <h3>Reproducing your issue</h3>
            <p>A report from a production system is a hypothesis. Someone has to build the environment, find the real cause and decide whether it is a bug, a misuse or a limit of the design.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-scale-balanced"></i>
          <div>
            <h3>Deciding what the project does and does not do</h3>
            <p>Every patch is also a commitment to maintain it for years. Saying no, or not yet, is most of the job, and it takes twenty years of knowing why the code looks the way it does.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-clipboard-check"></i>
          <div>
            <h3>Reviewing and merging</h3>
            <p>A change that works is not a change that is right. Review is where the edge cases, the compatibility breaks and the next release's surprises get caught, and it is the step that scales worst when code gets cheap.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-shield-halved"></i>
          <div>
            <h3>Security reports, before anything else</h3>
            <p>Handled first, for everyone, whatever its funding. A security report needs judgment about exposure and about who must be told, which is not something to delegate.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-code-branch"></i>
          <div>
            <h3>The next PostgreSQL major version</h3>
            <p>New releases change catalogs, protocols and behaviours that these tools depend on. Compatibility work starts from the first beta and is tracked on the <a href="/roadmap/">roadmap</a>.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-user-check"></i>
          <div>
            <h3>Answering for the release</h3>
            <p>When something breaks after an upgrade, a named person needs to understand why and fix it. That has not changed, and it is the one thing an assistant cannot be.</p>
          </div>
        </div>
      </div>
      <h2 class="h-lead"><i class="fa-solid fa-layer-group section-icon"></i>More code, the same number of reviewers</h2>
      <p class="subtitle">Why maintenance funding matters more now, not less</p>
      <p>Generating a patch costs almost nothing today, and more people contribute because of it. That is mostly good news: a fix that arrives upstream is better than a private fork. But every contribution still has to be read, understood, tested and either merged or declined by a person, and that capacity did not grow. The Kubernetes project <a href="https://kubernetes.io/blog/2026/06/26/open-source-maintainership-in-the-age-of-ai/" target="_blank" rel="noopener">describes the same imbalance</a>: AI made generating code fast, with very little improvement in maintaining code bases. Thoughtworks calls it the <a href="https://www.thoughtworks.com/insights/blog/open-source/zero-cost-fallacy-open-source-agentic-era" target="_blank" rel="noopener">zero-cost fallacy</a>: cheaper generation does not make the human work of maintenance free.</p>
      <p>For a four-project portfolio with one maintainer, that is the whole case for funding. Funded tiers get a written first assessment of their issues within 5 business days. Without funding, issues and pull requests wait in the public queue, and <a href="/#evidence">the numbers show how long</a>.</p>
      <h2 class="h-lead"><i class="fa-solid fa-people-group section-icon"></i>Where open source projects are landing</h2>
      <p class="subtitle">Different labels, the same rule: a human answers for the change</p>
      <p>Projects are writing AI policies, and they converge on one point. A <a href="https://arxiv.org/abs/2605.16706" target="_blank" rel="noopener">study of 1,000 popular GitHub repositories</a> found 118 AI policies for contributors. Most allow AI-assisted contributions, about half require disclosing them, and three quarters require a human in the loop.</p>
      <div class="ai-stats">
        <div class="ai-stat"><b>118</b><span>AI policies found among 1,000 popular repositories</span></div>
        <div class="ai-stat"><b>51%</b><span>of those policies require disclosing AI assistance</span></div>
        <div class="ai-stat"><b>74%</b><span>require a human in the loop</span></div>
      </div>
      <p class="ai-source">Hora and Robbes, <a href="https://arxiv.org/abs/2605.16706" target="_blank" rel="noopener">AI Policy, Disclosure, and Human in the Loop</a>, ICSME 2026.</p>
      <p>The big projects agree on the principle and differ on the label. The <a href="https://docs.kernel.org/process/coding-assistants.html" target="_blank" rel="noopener">Linux kernel</a> does not let an AI agent add a Signed-off-by tag: only a human can certify the Developer Certificate of Origin, and that human reviews the code, checks the licensing and takes full responsibility. It asks for an Assisted-by tag to record the tool. <a href="https://kubernetes.io/blog/2026/06/26/open-source-maintainership-in-the-age-of-ai/" target="_blank" rel="noopener">Kubernetes</a> asks contributors to disclose AI assistance in the pull request description, forbids AI co-author and assisted-by trailers on commits, and closes pull requests whose author cannot explain the change. Opposite conventions, the same answer to the same question: who is responsible?</p>
      <h2 class="h-lead"><i class="fa-solid fa-file-signature section-icon"></i>The rules for these four projects</h2>
      <p class="subtitle">pgloader, pgcopydb, pg_auto_failover and pgextwlist</p>
      <div class="list-divided">
        <div class="list-divided-item">
          <i class="fa-solid fa-user"></i>
          <div>
            <h3>A person answers for every change</h3>
            <p>Whatever tools were used, I review, test and merge every change in these projects, and I am accountable for it. AI is a tool in that process, not an author.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-handshake"></i>
          <div>
            <h3>AI-assisted contributions are welcome</h3>
            <p>A fix that lands upstream beats a private fork, whoever or whatever drafted it. The rule is the same as for any contribution: you have read it, run it, and can explain it.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-eye"></i>
          <div>
            <h3>Say so when AI materially helped</h3>
            <p>A line in the pull request description is enough. It tells the reviewer how closely to look; it is not a mark against the contribution.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-comments"></i>
          <div>
            <h3>Be there for the review</h3>
            <p>Review is a conversation between people. A pull request whose author cannot explain it, or whose answers to review comments are generated, will be closed with a reason.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-lock"></i>
          <div>
            <h3>Security reports are private and human</h3>
            <p>Use the private reporting channel in each repository's security policy. Please do not publish unverified, tool-generated vulnerability claims as public issues.</p>
          </div>
        </div>
      </div>
      <p>The policy lives in each repository's CONTRIBUTING file; this page explains why. Funded or not, it is the same for everyone.</p>
      <h2 class="h-lead"><i class="fa-solid fa-circle-question section-icon"></i>The questions people actually ask</h2>
      <p class="subtitle">Short answers</p>
      <dl class="ai-faq">
        <dt>Is my money just paying for AI tokens?</dt>
        <dd>No. Part of it pays for the tools, as it pays for CI, and that is a normal cost of maintaining software. What it buys is my time and judgment: reproducing, deciding, reviewing, releasing, and answering for it.</dd>
        <dt>Can't my team just do this with an AI assistant?</dt>
        <dd>You can draft a patch that way, and I would like to receive it. What you cannot get from an assistant is upstream: review by the person who knows the design, a place in a release, compatibility with the next PostgreSQL version, and not having to maintain a private fork yourself afterwards.</dd>
        <dt>Is AI-assisted code reviewed?</dt>
        <dd>Every change merged into these projects is reviewed by me, built, and run through the project's test suite, whatever helped draft it. These are open source tools provided as is, best effort, and that does not change with AI.</dd>
        <dt>Does it change the licence or the terms?</dt>
        <dd>No. The software stays under its open source licence, free to use. Membership buys an earlier look at your issues, a say in the roadmap, and tools that keep being maintained. <a href="/how-it-works/">The process is written down</a>, including what you do not buy.</dd>
      </dl>
    </div>
  </div>
</section>
<section class="section section_cta">
  <div class="wrapper">
    <div class="content">
      <h2>Fund the Part That Still Needs a Person</h2>
      <p class="subtitle">Review, security, compatibility and releases for the four tools your PostgreSQL operations depend on</p>
      <div class="buttons">
        <a href="/#pricing" class="btn btn-primary">See Pricing &amp; Tiers</a>
        <a href="/letters/" class="btn btn-secondary">Read the Latest Report</a>
      </div>
    </div>
  </div>
</section>
<section class="section section_author">
  <div class="wrapper">
    <div class="content">
      <h2>About the author</h2>
      <p>Hi! I'm Dimitri Fontaine. I have been using and contributing to open source software for the best part of twenty years, I am a PostgreSQL Major Contributor, and I wrote and maintain pgloader, pgcopydb, pg_auto_failover and pgextwlist. I write code almost every day, and I use the tools I describe on this page the way I describe them.</p>
    </div>
  </div>
</section>
