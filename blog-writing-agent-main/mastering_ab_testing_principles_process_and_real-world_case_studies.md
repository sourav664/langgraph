# Mastering A/B Testing: Principles, Process, and Real-World Case Studies

## Introduce A/B Testing and Its Importance

A/B testing is a straightforward yet powerful method of comparing two versions of a webpage, email, or product feature to identify which one performs better. By dividing users into two groups
Group A experiencing the original version and Group B exposed to the variant

teams can gather data-driven insights on what truly resonates with their audience.

This approach plays a critical role in reducing risks associated with product launches or marketing campaigns. Instead of relying on intuition or guesswork, A/B testing provides concrete evidence to make informed decisions. It helps optimize the user experience by systematically testing changes that could improve key metrics such as conversion rates, engagement, or revenue.

Common applications of A/B testing include website optimization

testing elements like headlines, button colors, or page layouts

email campaigns to improve open or click rates, and product feature tests to determine which functionalities users prefer. Incorporating A/B testing into your workflow ensures continuous improvement backed by real user behavior, ultimately driving growth and customer satisfaction.

> **[IMAGE GENERATION FAILED]** Core Components and Methodology of A/B Testing: from hypothesis creation to statistical validation.
>
> **Alt:** Diagram showing the A/B testing process flow from hypothesis to evaluation of metrics
>
> **Prompt:** Create a clear and professional diagram illustrating the core components of A/B testing: Hypothesis creation, random traffic split into Control and Variant groups, key metric selection (conversion rate, engagement, etc.), and statistical significance evaluation, with arrows showing the process flow.
>
> **Error:** 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_input_token_count, limit: 0, model: gemini-2.5-flash-preview-image\nPlease retry in 9.584640156s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'model': 'gemini-2.5-flash-preview-image', 'location': 'global'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_input_token_count', 'quotaId': 'GenerateContentInputTokensPerModelPerMinute-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '9s'}]}}


## Outline the Core Components and Methodology of A/B Testing

A/B testing is a systematic approach to comparing two or more versions of a webpage, app feature, or marketing message to determine which performs better against specific business objectives. Mastering its core components ensures reliable, actionable insights.

### Creating Hypotheses

The foundation of any A/B test is a clear hypothesis. This begins with analyzing user behavior and business goals to identify areas for improvement. For example, if data shows users often abandon a checkout page, a hypothesis might be: 	3implifying the checkout form will increase the completion rate.	4 Hypotheses should be specific and measurable, tying a predicted change to expected user responses or business metrics.

### Random Traffic Splitting and Group Setup

To test variations fairly, incoming traffic must be randomly divided into control and variant groups. The control group experiences the original version, while the variant group sees the change. Randomization ensures external factors are evenly distributed, preventing bias and providing a reliable comparison base. Maintaining equal group sizes and consistency in segmentation is critical to the validity of results.

### Selecting Key Metrics

Choosing the right metrics is central to evaluating success. Metrics should align with the tests goals

common ones include conversion rate (e.g., purchase completions), engagement measures (clicks, time spent), or retention rates. Focusing on primary metrics that directly tie to business objectives provides a clear signal, while secondary metrics can give additional context.

### Statistical Significance and Test Duration

A/B test results must reach statistical significance to be trusted. This means the observed differences arent due to random chance but reflect a genuine effect. Tools often calculate p-values or confidence intervals, with a common threshold set at 95% confidence. Equally important is running the test for an appropriate durationt too short, and results may be skewed by daily or weekly traffic variability; too long, and opportunity costs rise. Typically, tests run for a minimum of one to two weeks, depending on traffic volume.

By carefully crafting hypotheses, ensuring unbiased traffic splits, selecting targeted metrics, and respecting statistical rigor, A/B testing becomes a powerful method for data-driven product and marketing optimization. For real-world examples illustrating these principles, case studies demonstrate how thoughtful test design drives impactful decisions [Source](https://contentsquare.com/guides/ab-testing/examples/).

## Present a Step-by-Step Guide to Conducting an A/B Test

A/B testing is a powerful method to optimize product features, marketing strategies, or user experiences by comparing two versions of a variable to determine which performs better. Heres a clear, actionable process to design and execute an effective A/B test:

### Step 1: Define Clear Goals and Success Metrics  
Before launching any test, pinpoint what you want to achieve. Are you aiming to increase click-through rates, boost conversions, reduce bounce rates, or improve user engagement? Select specific, measurable success metrics tied to your goals

for example, a 10% increase in sign-ups or a 5% uplift in purchase completions. Clear goals keep the test focused and results meaningful.

### Step 2: Identify Variables to Test  
Choose one or more elements that might impact your metrics. Common variables include headline copy, call-to-action button designs, page layouts, images, or pricing options. Limit the scope to avoid confounding effects, testing one variable at a time if possible, to clearly attribute changes in performance.

### Step 3: Design Test Variations and Rollout Mechanism  
Create the alternative version(s) of your identified variable(s), ensuring only the intended change differentiates the variants. Use trusted A/B testing tools like Optimizely, VWO, or Amplitude (see [Best A/B Testing Tools for Growth Teams](https://amplitude.com/compare/best-ab-testing-tools)) to set up your test and randomly assign users to control or variant groups. Ensure your tool can handle traffic splitting and track relevant events.

### Step 4: Run the Test with Sufficient Sample Size and Timeframe  
Launch your test to a statistically relevant sample size to avoid premature conclusions. The duration varies based on your traffic volume and goal conversion rates but typically lasts between one to four weeks. Monitor the test to ensure steady traffic and avoid external factors (like holidays) skewing results.

### Step 5: Analyze Results Using Statistical Methods  
Once complete, analyze outcomes using confidence levels or p-values to determine if observed differences are statistically significant. Avoid stopping tests prematurely to catch false positives. Calculate the lift percentage in your success metric to assess impact and decide the winning variation confidently.

### Step 6: Implement Changes and Plan Follow-Up Tests  
Roll out the winning variation fully to all users and communicate improvements to stakeholders. Document learnings and integrate them into future test ideas for continuous optimization. A/B testing is iterative

use insights gleaned to fuel a culture of data-driven improvement.

By following these steps, teams can systematically improve user experience and business outcomes with confidence. For inspiration, consider real-world cases where companies doubled conversions or significantly improved user engagement through targeted A/B testing strategies ([source](https://contentsquare.com/guides/ab-testing/examples/)).

Mastering this process empowers product managers, marketers, and UX designers to make smarter, evidence-based decisions that drive growth.

## Discuss Common Challenges and How to Avoid Them in A/B Testing

A/B testing can deliver powerful insights but only when executed carefully. To avoid pitfalls that undermine reliability, keep these challenges in mind:

- **Avoid Biased Samples via Proper Randomization:** Ensuring your test groups are truly randomized prevents sample bias. Assign users to variants using automated tools or algorithms that evenly distribute participants, avoiding any selection preference that skews results.

- **Beware of Multiple Variable Changes:** Testing more than one element at once complicates understanding which change drove results. Instead, isolate variables by changing only one element per test to keep cause and effect clear.

- **Wait for Statistical Significance:** Acting on premature data can lead to false conclusions. Monitor your test until it reaches a pre-defined significance threshold

commonly a 95% confidence level

to confirm results arent due to chance.

- **Manage Seasonal and External Factors:** External events or seasonal trends can affect user behavior and introduce noise. Schedule tests to minimize overlap with holidays or major market changes, or run parallel control tests to detect these influences.

- **Use Proper Segmentation and Personalization:** Recognize that different user segments may respond uniquely to changes. Segment your audience based on demographics or behavior, and consider personalized testing approaches to tailor experiences effectively.

By addressing these challenges, you enhance data integrity and trust in your A/B testing outcomes. For example, a recent case study demonstrated how clear segmentation helped a retail site increase conversion rates by tailoring offers per customer group, avoiding a one-size-fits-all approach [Source](https://contentsquare.com/guides/ab-testing/examples/). Applying such best practices ensures your experimentation drives meaningful product and marketing improvements.

## Showcase Real-World Case Studies of Successful A/B Tests

A/B testing is a powerful tool for optimizing user experience and driving conversion, yet not all scenarios lend themselves to straightforward split tests. Leading companies have adopted diverse approaches to overcome such challenges and maximize impact. Here, we explore real-world case studies that reveal how industry leaders leverage A/B testing and qualitative insights to achieve measurable growth.

> **[IMAGE GENERATION FAILED]** Real-World Case Studies of A/B Testing: Visual summary highlighting companies (Amazon, Contentsquare, Shopify) and key outcomes.
>
> **Alt:** Visual summary of real-world A/B testing case studies from Amazon, Contentsquare, Shopify, and others
>
> **Prompt:** Design an infographic-style image summarizing multiple real-world A/B testing case studies: Amazon's qualitative approach, Contentsquare's human interaction conversion increase, Shopify's offer and speed testing, Brooks Running and ClassPass optimizations, JAXXON holiday campaign. Use icons and brief text labels for each case study, emphasizing outcomes like conversion uplift percentages and testing focus areas.
>
> **Error:** 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_input_token_count, limit: 0, model: gemini-2.5-flash-preview-image\nPlease retry in 8.330281647s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_input_token_count', 'quotaId': 'GenerateContentInputTokensPerModelPerMinute-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '8s'}]}}


### Amazons Qualitative Approach When A/B Tests Arent Viable

Amazon, known for its data-driven culture, recognizes that not every hypothesis can be tested through traditional A/B experiments. In situations where testing is impractical

such as fundamental design overhauls or features with long-term effects

Amazon employs rigorous qualitative research. This includes user interviews, behavior analysis, and heuristic evaluations to gather rich insights that inform decisions.

This qualitative lens supplements their quantitative testing framework, enabling nuanced understanding and confident decision-making before investing in large-scale rollout or costly tests. This approach highlights the importance of mixed methods in product optimization beyond strict A/B environments ([Source](https://www.mindtheproduct.com/beyond-launch-metrics-two-case-studies-in-crafting-a-b-tests/)).

### Adding Human Interaction Boosted Conversions by 24%

A striking case from Contentsquare demonstrates how integrating human interaction elements

such as live chat support or personalized assistance

can significantly improve conversion rates. Their case study showed that introducing interactive, real-time support on e-commerce sites resulted in a 24% lift in conversions. This increase underscores how blending automated user experiences with human touchpoints can enhance trust and reduce friction during the purchase journey ([Source](https://contentsquare.com/guides/ab-testing/examples/)).

### Shopifys Focused Testing on Offers and Journey Speed

Shopify emphasizes validating offers and streamlining user journeys as core A/B testing strategies. For example, Shopify merchants conduct experiments centered around pricing promotions and discounts to determine which offers resonate best with their audiences. Beyond offers, Shopify stresses speed optimization in the checkout process

testing faster page loads and reduced steps to minimize cart abandonment.

One key takeaway is Shopifys methodology of tightly aligning test goals with direct business outcomes, like purchase validation and decreased friction, which produces actionable insights to boost revenue and customer satisfaction ([Source](https://www.replo.app/blog/a-b-test-examples-for-shopify)).

### Brooks Running and ClassPass: Improving Customer Conversion Metrics

Brooks Running executed A/B tests targeting product page design and messaging. By simplifying navigation and optimizing calls to action, they increased engagement and conversions significantly. Similarly, ClassPass experimented with membership plan presentation and personalization, resulting in improved subscription rates.

Both brands demonstrated that testing can refine how information is communicated and improve decision-making clarity

ultimately enhancing funnel progression and customer retention ([Source](https://contentsquare.com/guides/ab-testing/examples/)).

### JAXXONs Holiday Campaign Benefits from A/B Testing

JAXXONs holiday marketing campaign leveraged A/B testing to optimize email subject lines, promotional banners, and landing page layouts. The tests revealed which creative elements and messaging resonated most during the high-traffic season, driving increased open rates, click-throughs, and conversions.

This case underscores how rigorous testing during seasonal campaigns can capitalize on consumer intent peaks and improve ROI by delivering targeted, tested experiences that outperform generic marketing ([Source](https://contentsquare.com/guides/ab-testing/examples/)).

---

Together, these case studies reveal diverse strategies companies use to harness A/B testing effectively

or complement it with qualitative research

for substantial business impact. Whether through nuanced human interaction, focused offer validation, or seasonal campaign experimentation, actionable insights from testing empower product managers, marketers, and UX designers to optimize with confidence and precision.

## Introduce Popular Tools and Platforms for A/B Testing in 2026

In 2026, A/B testing has evolved into a sophisticated practice supported by a variety of tools designed to streamline experimentation and deliver actionable insights. Heres a look at some of the most popular platformsOptimizely, VWO, Amplitude, and Crazy Eggand what sets them apart.

### Optimizely
Optimizely remains a leader in the A/B testing space due to its robust experimentation capabilities, user-friendly interface, and advanced targeting options. It offers comprehensive real-time reporting and dynamic audience segmentation, enabling precise personalization. Additionally, Optimizely integrates seamlessly with major CRM and marketing platforms like Salesforce and HubSpot, making it ideal for marketers looking to connect testing outcomes directly with customer data and campaign results ([Source](https://www.optimizely.com/optimization-glossary/ab-testing/)).

### VWO (Visual Website Optimizer)
VWO excels at balancing ease of use with powerful features tailored for growth teams. It provides an intuitive visual editor, heatmaps, and session recordings, which help UX designers and product managers understand user behavior beyond simple conversion metrics. VWO's SEO A/B testing features allow marketers to optimize organic traffic without risking page ranking drops ([Source](https://vwo.com/blog/seo-ab-testing-tool/)). Its integration capabilities support e-commerce platforms like Shopify and Magento, streamlining test implementation and data synchronization.

### Amplitude
Amplitude stands out for its AI-driven automation and data analytics strength. It offers experiment prioritization using machine learning to surface the most impactful tests. Its real-time reporting dashboards help data analysts quickly interpret results and iterate on experiments. With native integrations to modern CRM and e-commerce tools such as Segment and BigCommerce, Amplitude facilitates a holistic view of customer experience across multiple touchpoints ([Source](https://amplitude.com/compare/best-ab-testing-tools)).

### Crazy Egg
Crazy Egg focuses on visual insights through heatmaps and scrollmaps, which complement traditional A/B testing. It helps product teams identify hot spots and potential friction points on a website. While its A/B testing features may be simpler than other tools, Crazy Egg offers affordable plans ideal for startups and smaller teams. Integration options include popular platforms like WordPress and Shopify, ensuring smooth deployment without heavy technical overhead ([Source](https://qualaroo.com/blog/best-ab-testing-tools/)).

### AI-Driven Automation and Real-Time Reporting
All four tools leverage AI-driven automation to varying extents

whether to automate test creation, prioritize hypotheses, or flag statistically significant results. Real-time reporting is now an expectation rather than a luxury, enabling stakeholders to react swiftly and optimize campaigns on the fly.

### Integration With CRM, Marketing, and E-Commerce Platforms
Integration plays a critical role in maximizing A/B testing value. By connecting testing tools with CRMs and marketing stacks, teams gain richer data for segmentation and personalized experiences. Likewise, integrating with e-commerce platforms allows direct influence on product pages, checkout processes, and customer journeys with validated learning.

### Choosing the Right Tool for Your Use Case
When selecting a tool, consider your budget and experimentation goals. Larger enterprises may favor Optimizely or Amplitude for their depth and AI capabilities, while startups and smaller teams might opt for Crazy Egg or VWO for affordability and ease of use. Also factor in your teams technical expertise, integrations needed, and the scale of experimentation desired.

In summary, modern A/B testing platforms in 2026 combine powerful analytics, automation, and integrationshelping product managers, marketers, and UX designers run smarter tests that accelerate growth and improve user experience.

[Sources: Optimizely, VWO, Amplitude, Qualaroo]

## Explore Emerging Trends and The Future of A/B Testing

A/B testing continues to evolve rapidly, driven by innovations that make experiments faster, more intelligent, and impactful. One of the most significant advances is the integration of **AI and predictive analytics** into test design and outcome forecasting. By analyzing vast datasets in real time, AI models can suggest promising variants and predict winners before experiments conclude, reducing time wasted on low-impact tests and accelerating decision-making cycles. This approach enhances the precision and efficiency of experimentation, empowering teams to iterate more effectively [Source](https://amplitude.com/blog/ab-testing-trends).

Another emerging trend is **multi-stage user journey testing**, which extends A/B experiments beyond single touchpoints to evaluate the impact of changes throughout a complete customer journey. Rather than testing isolated elements, this method tracks user behavior across multiple interactions, providing a holistic view of how different experiences affect conversion or retention metrics. Coupled with **warehouse-native analytics**, organizations now leverage data infrastructure directly connected to their experimentation platforms, enabling deeper insights through seamless access to comprehensive historical and behavioral data [Source](https://www.optibase.io/blog/future-ab-testing-trends).

To improve statistical robustness and collaboration, many teams are adopting **group sequential testing** techniques. This methodology allows interim analyses at predefined stages without inflating false-positive rates, enabling early stopping for either success or futility. Group sequential designs foster efficient resource use and facilitate stakeholder involvement throughout the test, enhancing transparency and confidence in results [Source](https://www.sitespect.com/top-5-a-b-testing-trends-for-2025/).

Lastly, **continuous real-time variant testing** is gaining traction, moving away from fixed-duration tests to dynamic experimentation where variants evolve and adapt based on incoming data. This approach supports **enhanced personalization**, tailoring experiences to individual user segments in near real time using machine learning. By constantly optimizing user experiences at scale, businesses can maximize engagement and conversion more effectively than with traditional static tests [Source](https://vwo.com/blog/ab-testing-tips/).

In summary, A/B testings future lies in smarter automation, integrated analytics, more nuanced experimental designs, and dynamic personalization all driving faster insights and greater business impact. Staying abreast of these trends is essential for product managers, marketers, and data teams aiming to harness the full potential of experimentation.

## Conclude with Best Practices and Recommendations for Getting Started

Starting your journey with A/B testing is both exciting and rewarding, especially when you follow a set of best practices. Begin with simple, clearly defined tests focused on one variable at a timethis keeps your results interpretable and actionable. Quality data is crucial, so ensure your sample sizes are sufficient and your experiments run long enough to achieve statistical significance, avoiding premature conclusions. Embrace incremental experimentation by testing small changes regularly; this iterative approach promotes continuous learning and steady improvement over time.

For ongoing growth, tap into resources like Optimizelys extensive testing ideas and VWOs expert tips, and consider joining communities such as the Mind the Product forum or other UX and analytics groups. These platforms provide valuable support, case studies, and evolving strategies to elevate your experiments. With these recommendations, youll be well-equipped to make data-driven decisions that optimize your user experience and business outcomes.

> **[IMAGE GENERATION FAILED]** Best Practices and Recommended Tools for A/B Testing: flowchart with key advice and popular platforms (Optimizely, VWO, Amplitude, Crazy Egg).
>
> **Alt:** Illustrated guide of best practices and recommended tools for A/B testing
>
> **Prompt:** Create a visually engaging illustrated guide that combines best practices for A/B testing (defining goals, one variable at a time, proper sample size, significance, iterative testing) with logos and brief highlights of recommended tools (Optimizely, VWO, Amplitude, Crazy Egg). Use a clean flowchart or infographic style suitable for a blog tutorial.
>
> **Error:** 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_input_token_count, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\nPlease retry in 6.829826598s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_input_token_count', 'quotaId': 'GenerateContentInputTokensPerModelPerMinute-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '6s'}]}}
