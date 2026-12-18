---
title: "How Funded Maintenance Works"
slug: how-it-works
description: "What membership buys, what it does not, and the process behind it: first assessments, order of work, releases, security, measurement and continuity for pgloader, pgcopydb, pg_auto_failover and pgextwlist."
---

<section class="section section_hero_dark">
  <div class="wrapper">
    <div class="content">
      <p class="hero-kicker">The process, in writing</p>
      <h1>How Funded Maintenance Works</h1>
      <p class="subtitle">What you buy, what you do not, and what you can check afterwards</p>
      <p>The software is open source, as is, best effort. The aim is tools that are maintained sustainably and predictably, and that is only possible because funding pays for the maintainer's time and gives them my full focus. How the work is done, in the open, is offered to everyone, not just to paying members, and I publish whether I kept to it. I do not promise outcomes.</p>
      <div class="buttons">
        <a href="/#pricing" class="btn btn-primary">See Pricing &amp; Tiers</a>
        <a href="/letters/" class="btn btn-secondary">Read the Latest Report</a>
      </div>
    </div>
  </div>
</section>

<section class="section section_what">
  <div class="wrapper">
    <div class="content">
      <h2 class="h-lead"><i class="fa-solid fa-scale-balanced section-icon"></i>What You Buy, and What You Do Not</h2>
      <p class="subtitle">So procurement and engineering read the same thing</p>
      <div class="list-divided">
        <div class="list-divided-item">
          <i class="fa-solid fa-circle-check"></i>
          <div>
            <h3>You buy</h3>
            <p>Continuity: the four tools stay maintained, with the companies that run them funding the work together. A written first assessment of your issues within 5 business days (a target). Your issues looked at ahead of the public queue. A say in the roadmap, at the level of your tier. Access to the author, asynchronously, by GitHub or email, within the same 5-business-day target. A public quarterly report that shows what was done.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-circle-xmark"></i>
          <div>
            <h3>You do not buy</h3>
            <p>A guaranteed fix, or a guaranteed date. An SLA, on-call, or 24x7 operations. Support for your application or your infrastructure. Custom development (that is a Release Sponsor or a quote). Indemnification or a warranty: the software is provided as is, under its open source license.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-handshake-angle"></i>
          <div>
            <h3>If you need those</h3>
            <p>You want an operations provider with an on-call rota and a contract, not this program. <a href="https://yesql.fr/en/enterprise/">Working with me</a> says who does that well, and the two are complementary: they run your production, this program keeps the tools they run maintained.</p>
          </div>
        </div>
      </div>
      <p>In legal terms this is an obligation of means, not of result: I commit to doing the work properly and openly, not to the outcome of every report.</p>
    </div>
  </div>
</section>

<section class="section section_works">
  <div class="wrapper">
    <div class="content">
      <h2><i class="fa-solid fa-route section-icon"></i>The Life of an Issue</h2>
      <p class="subtitle">Asynchronous and in public, on purpose &mdash; no calls, no private tracker</p>
      <ol class="steps-linear">
        <li>
          <span class="step-n">01</span>
          <h3>You file it</h3>
          <p>On the project's GitHub repository, like everyone. Mention your organisation so the issue is routed to your tier.</p>
        </li>
        <li>
          <span class="step-n">02</span>
          <h3>First assessment</h3>
          <p>Funded tiers get a written first assessment within 5 business days (a target): reproduced, needs more information, scheduled for a release, or declined with a reason.</p>
        </li>
        <li>
          <span class="step-n">03</span>
          <h3>Scheduled</h3>
          <p>Reproducible fixes are scheduled into a release cycle, in the order described below.</p>
        </li>
        <li>
          <span class="step-n">04</span>
          <h3>Released</h3>
          <p>Fixes ship in a public release, upstream, for everyone. You stop maintaining a workaround.</p>
        </li>
        <li>
          <span class="step-n">05</span>
          <h3>Accounted for</h3>
          <p>Whatever happened to your issue, it shows up in the quarterly report: what shipped, what did not, and whether the 5-business-day target was met.</p>
        </li>
      </ol>
    </div>
  </div>
</section>

<section class="section section_prioritized">
  <div class="wrapper">
    <div class="content">
      <h2><i class="fa-solid fa-arrow-up-9-1 section-icon"></i>Order of Work</h2>
      <p class="subtitle">What "ahead of the public queue" means precisely</p>
      <ol class="priority_list">
        <li><strong>Security reports and data-loss bugs come first, for everyone,</strong> whatever the tier. Funding never buys a place ahead of a vulnerability.</li>
        <li><strong>Funded tiers next,</strong> in the order they are reported. Sponsor members and Platinum partners also get reserved development time.</li>
        <li><strong>The public queue last,</strong> best effort, as before.</li>
      </ol>
      <p>A Priority fix puts one blocker you name at the top of the funded queue and schedules it for the next release.</p>
    </div>
  </div>
</section>

<section class="section section_what">
  <div class="wrapper">
    <div class="content">
      <h2 class="h-lead"><i class="fa-solid fa-code-branch section-icon"></i>Releases and PostgreSQL Versions</h2>
      <p class="subtitle">A cadence that funding makes possible</p>
      <div class="list-divided">
        <div class="list-divided-item">
          <i class="fa-solid fa-tag"></i>
          <div>
            <h3>Releases target a quarterly cadence</h3>
            <p>That is the goal. Each cycle happens because funding covers it; when it does not, the report says so plainly. Release Sponsors can fund and shape one specific cycle.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-database"></i>
          <div>
            <h3>New PostgreSQL majors, tracked in the open</h3>
            <p>Compatibility with each new PostgreSQL major version is worked on from the first beta, and its status is published on the <a href="/roadmap/">roadmap</a>. Not every project is worked on every week, and the reports show which ones were. A setup that used to work and stops working, because of a new PostgreSQL major version or a new operating system, is looked at whether the project is funded or not.</p>
          </div>
        </div>
        <div class="list-divided-item">
          <i class="fa-solid fa-layer-group"></i>
          <div>
            <h3>Supported versions</h3>
            <p>Only the current release and the development branch are supported. Fixes, security fixes included, land there; to get one, upgrade to the current release.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section_what">
  <div class="wrapper">
    <div class="content">
      <h2 class="h-lead"><i class="fa-solid fa-shield-halved section-icon"></i>Security</h2>
      <p class="subtitle">One process, the same for every user</p>
      <p>Each repository has a security policy that says how to report a vulnerability privately, which versions are supported, and what to expect. Reports are acknowledged within 10 business days, assessed within 4 weeks, and closed within 6 months with a fix and a public advisory. These are targets, and I tell reporters when I expect to miss one. Disclosure is coordinated and reporters are credited. Funding does not change any of this: security reports come before any other work, and members get no access to private vulnerability details. Reports stay private for everyone until they are public, so that the people who reported and the people who fix are the only ones who know.</p>
    </div>
  </div>
</section>

<section class="section section_what">
  <div class="wrapper">
    <div class="content">
      <h2 class="h-lead"><i class="fa-solid fa-chart-line section-icon"></i>What Is Measured and Published</h2>
      <p class="subtitle">Targets are only worth something if you can check them</p>
      <p>Every quarterly report publishes two numbers, computed from the GitHub trackers: the share of outside issues and pull requests that got a first maintainer reply within 7 days (the same table as on the <a href="/#evidence">home page</a>), and, for funded tiers, how many first assessments met the 5-business-day target. There is no penalty clause, because this is a commitment of means. What I do instead is publish the numbers, including when they are bad.</p>
    </div>
  </div>
</section>

<section class="section section_what">
  <div class="wrapper">
    <div class="content">
      <h2 class="h-lead"><i class="fa-solid fa-door-open section-icon"></i>Continuity</h2>
      <p class="subtitle">What happens if I ever stop</p>
      <p>If I ever stop maintaining one of these projects, funders get written notice first. The code stays under its open source license, so anyone can take it over or fork it, and nothing about your usage depends on me. Funding exists precisely to make that day less likely.</p>
    </div>
  </div>
</section>

<section class="section section_what">
  <div class="wrapper">
    <div class="content">
      <h2 class="h-lead"><i class="fa-solid fa-file-invoice section-icon"></i>Procurement</h2>
      <p class="subtitle">Invoiced by a French company, with the paperwork you expect</p>
      <p>YeSQL, a French SAS, invoices every tier, annually or monthly, by bank transfer, with your purchase-order number on the invoice (partner Platinum is invoiced quarterly). Registration, VAT number and bank details are on the <a href="https://yesql.fr/en/legal-notice/">legal notice</a>, and supplier-onboarding paperwork is no trouble. The 30-day refund applies to every tier.</p>
    </div>
  </div>
</section>

<section class="section section_cta">
  <div class="wrapper">
    <div class="content">
      <h2>Questions Before You Decide</h2>
      <p class="subtitle">The answers above are the answers; the rest is in the pricing section</p>
      <div class="buttons">
        <a href="/#pricing" class="btn btn-primary">See Pricing &amp; Tiers</a>
        <a href="mailto:dim@tapoueh.org" class="btn btn-secondary">Write to Dimitri</a>
      </div>
      <p class="tier-note">This page is not a legally binding agreement. Use of the software is governed by its open source license, and your membership by the terms of your order, which do not include this page unless they say so.</p>
    </div>
  </div>
</section>
