# A/B Testing Demystified: Practical Insights with Real-World Case Studies

## Introduce the Fundamentals of A/B Testing

A/B testing is a straightforward yet powerful method used to compare two variations of a webpage, app feature, advertisement, or any digital experience to determine which one performs better. Its core objective is simple: by presenting different versions to separate user groups, you can gather clear data on which variation leads to more desirable outcomeswhether that's higher click-through rates, increased conversions, or improved user engagement.

In digital marketing, A/B testing helps optimize campaign elements like headlines, CTAs, or images to boost revenue and audience interaction. In product development, it allows teams to validate design choices or new features before full-scale launches, reducing guesswork. UX designers use A/B tests to refine user flows and interfaces based on actual behavior rather than assumptions, ensuring a smoother and more intuitive experience. Essentially, A/B testing supports data-driven decision making across various domains where user behavior impacts business success.

To run effective A/B tests, there are four key components to understand:

- **Control Group:** This is the baseline or original version of what you're testing.
- **Variant Group(s):** One or more new versions with specific changes you want to evaluate.
- **Metrics:** Quantifiable measures (such as conversion rate, average session duration, or bounce rate) used to compare performance between groups.
- **Hypothesis Formulation:** A clear, testable prediction about how the variant will perform relative to the control based on the change introduced.

One critical aspect often overlooked is the importance of **statistical significance** and adequate **sample size**. Without enough data or a high enough confidence level to distinguish genuine performance differences from random chance, test results can be misleading, potentially leading to poor decisions. Ensuring your experiment runs long enough and includes enough users safeguards the reliability of conclusions drawn from your A/B testing efforts.

By grasping these fundamentals, product managers, marketers, UX professionals, and data analysts can confidently design tests that deliver actionable insights and measurable improvements in their digital experiences.

> **[IMAGE GENERATION FAILED]** Core components of A/B Testing explained visually
>
> **Alt:** Diagram illustrating A/B testing fundamentals including control and variant groups, metrics, and hypothesis formulation
>
> **Prompt:** Create a clean, professional diagram showing the four key components of A/B testing: Control Group, Variant Group(s), Metrics, and Hypothesis Formulation. Use simple labeled boxes or icons with arrows indicating the flow from hypothesis to testing groups and metric comparison to results. Highlight statistical significance and sample size as important factors.
>
> **Error:** 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_input_token_count, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\nPlease retry in 21.287026988s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_input_token_count', 'quotaId': 'GenerateContentInputTokensPerModelPerMinute-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '21s'}]}}


## Outline the Step-by-Step Process of Running an A/B Test

Running an effective A/B test involves a clear, methodical approach to ensure valid results that can drive informed decisions. Heres a step-by-step guide to help you plan and execute an A/B test with confidence:

### 1. Hypothesis Generation Based on User Insights or Data Analytics

The foundation of any A/B test is a well-defined hypothesis. Start by analyzing user behavior data, customer feedback, or product usage patterns to identify areas for improvement. For example, you might notice a drop-off on a checkout page or a low click rate on a call-to-action button. Formulate a hypothesis such as, *Changing the color of the signup button to green will increase click-through rates.* This step ensures your test is purposeful and tied to measurable goals.

### 2. Designing Test Variants Focused on a Single Variable

A/B tests work best when comparing a single element at a time. This allows you to directly attribute any difference in performance to the specific change. For instance, if your hypothesis involves button color, design two variants: one with the original color (control) and one with the green button (variant). Avoid testing multiple changes simultaneously as it complicates interpretation and risks inconclusive results.

### 3. Setting Key Performance Indicators (KPIs) and Tracking Metrics

Before launching, decide on the KPIs that will measure the success of your test. These could include click-through rates, conversion rates, average order value, or engagement time depending on your goal. Make sure to set up robust tracking through analytics tools or event-tracking platforms to capture these metrics accurately. Clear KPIs provide a benchmark against which to evaluate results meaningfully.

### 4. Implementing the Test in a Controlled Environment with Random User Assignment

A critical part of A/B testing is ensuring unbiased comparison by randomly assigning users to either the control or variant group. This randomization minimizes confounding factors like time of day, user demographics, or device type. Typically, youl implement the test using A/B testing platforms or SDKs that handle user segmentation and traffic allocation behind the scenes, maintaining consistent user experience and data integrity.

### 5. Analyzing Results and Making Data-Driven Decisions

Once your test reaches a statistically valid sample size, analyze the data to confirm or reject your hypothesis. Use statistical significance tests to determine if observed differences are unlikely to be due to chance. If the variant performs better on your chosen KPIs, consider rolling out the change permanently. If not, review your assumptions, or test alternative ideas. Avoid cherry-picking or overstating results to preserve scientific rigor.

### 6. Tools Commonly Used for A/B Testing

The choice of testing tools depends on your budget, technical skills, and scale. Popular options for different needs include:

- **Google Optimize**: Free and user-friendly, ideal for beginners and small to medium websites.
- **Optimizely**: Offers advanced targeting and personalization, suitable for enterprise-level testing.
- **VWO**: Comprehensive platform with heatmaps and behavioral analytics integrations.
- **Firebase A/B Testing**: Perfect for mobile apps, integrated with Google Analytics.
- **Statsig and Personizely**: Developer-friendly platforms offering robust feature flagging and experimentation capabilities.

These tools simplify experiment setup, randomization, data collection, and reporting, enabling teams from product managers to analysts to collaborate effectively.

> **[IMAGE GENERATION FAILED]** Comparison of leading A/B testing tools and platforms
>
> **Alt:** Table comparing popular A/B testing tools with their key features and ideal use cases
>
> **Prompt:** Design a clear table listing popular A/B testing tools (Google Optimize, Optimizely, VWO, Firebase A/B Testing, Statsig, Personizely) with columns for Features, Ideal Use Case, and Platform (web/mobile/both). Use icons representing web and mobile, and highlight key features like ease of use, targeting, and analytics integrations.
>
> **Error:** 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_input_token_count, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\nPlease retry in 19.803861275s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_input_token_count', 'quotaId': 'GenerateContentInputTokensPerModelPerMinute-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '19s'}]}}


---

Following this structured methodology ensures that your A/B tests lead to actionable insights rather than guesswork, ultimately enhancing user experience and business outcomes. For practical inspiration, exploring detailed case studies from recent campaigns can further illustrate these principles in action ([Source](https://vwo.com/blog/ab-testing-examples/), [Source](https://firebase.google.com/docs/ab-testing/case-studies)).

## Common Pitfalls and How to Avoid Them in A/B Testing

A/B testing is a powerful tool for optimizing digital experiences, but it is prone to common mistakes that can undermine the validity of your results. Understanding these errors and how to avoid them is essential for credible and actionable insights.

### Testing Multiple Variables Without Proper Design

One frequent mistake is testing several variables at once without a clear experimental design. This confounds results and makes it impossible to know which change caused an effect. To avoid this, use *multivariate testing* if you want to test multiple factors simultaneously or isolate one variable per A/B test cycle.

### Stopping Tests Too Early or Letting Them Run Too Long

Stopping a test prematurely can lead to false positives, as results might fluctuate dramatically before reaching stability. Conversely, running a test longer than necessary wastes resources and may expose you to external influences like seasonality. Always determine your sample size and duration *before* starting the test, based on expected conversion rates and statistical power.

### Insufficient Sample Size for Statistical Significance

Running tests with too few users increases the risk of inconclusive or misleading outcomes. Without enough data, the statistical significance of observed differences cannot be trusted. Use sample size calculators or statistical guidelines tailored to your context to ensure you enroll enough participants for robust conclusions.

### Ignoring Differences Among User Segments

Aggregating data from diverse user segments without considering their behavioral differences can skew interpretations. For example, an A/B test on a mobile app might show no overall change but could hide improvement in a key user subgroup. Segment your analysis by attributes such as device type, geography, or user cohort to capture nuanced effects.

### Maintaining Test Integrity by Avoiding User Overlap and Interaction Effects

Allowing the same user to be exposed to multiple variants or overlapping tests can create interaction effects that invalidate results. Use proper traffic allocation and test sequencing to prevent users from seeing more than one variant or participating in concurrent tests. This ensures that the test comparisons remain clean and unbiased.

By vigilantly addressing these pitfalls, you can significantly improve the reliability of your A/B tests and confidently drive decisions that enhance your product and user experience.

## Case Study: E-commerce Optimization Through CTA Text Changes

One powerful illustration of A/B testings impact comes from Going, an e-commerce platform that optimized its call-to-action (CTA) button text to drive trial signups. Originally using a generic phrase on their CTA button, Going tested a more explicit and value-driven phrase: changing it to **Trial for free.**

### Experimental Setup

The experiment involved randomly splitting users visiting the trial signup page into two groups. Group A saw the original CTA, while Group B encountered the revised text. The test was conducted over several weeks to collect statistically significant data across diverse traffic sources and user segments. This ensured the findings were robust and applicable to their target audiences behavior patterns.

### Results and Insights

The outcome was striking: trial starts **increased by 104%** when users clicked the clearer, benefit-focused CTA. This jump underscores the importance of phrase clarity and directly communicating the value proposition. The phrase Trial for free reduces hesitation by addressing common barrierscost concerns and uncertaintymaking the choice straightforward and appealing.

This case reinforces a key testing principle: even subtle changes in wording can drastically influence user perception and action. Users respond better when CTAs explicitly state what they get and alleviate common doubts or fears.

### Actionable Takeaways

- **Be clear and direct:** Avoid vague language. A CTA should clearly express what action the user will take and what benefit they receive.
- **Address user friction:** Use wording that removes uncertainty or perceived risk, e.g., free, instant, or no credit card required.
- **Test real user segments:** Ensure your experiment targets a representative sample of your actual audience to get reliable insights.
- **Measure meaningful metrics:** Focus on outcomes like signups or purchases, not just clicks, to assess real business impact.

By applying these lessons, product managers and marketers around the world can harness A/B testing to optimize CTAs and achieve significant conversion uplifts in their domains.

[Source](https://www.nudgenow.com/blogs/ab-testing-examples-digital-marketing-growth), [Source](https://vwo.com/blog/ab-testing-examples/)

## Case Study: Mobile App User Engagement Improvement with Video Paywall Testing

Mobile apps rely heavily on user engagement and effective monetization strategies. Peptalk, a motivational and wellness mobile app, employed A/B testing focused on video paywall variants to optimize premium subscription conversions. Their approach highlights how subtle changes in UI elements can significantly influence user behavior and revenue outcomes.

### Peptalks Video Paywall Testing Approach

Peptalk aimed to improve the conversion rate of free users upgrading to premium subscriptions by experimenting with different video paywall formats. The team created several variants of the paywall screen featuring diverse video placements and formats designed to encourage users to engage with the premium content offer. For example, some variants showcased an autoplay video clip prominently, while others integrated smaller, non-autoplay video elements alongside subscription benefits. This testing was intended to discover which style maximized user interaction without causing drop-off due to over-aggressiveness.

### User Segmentation and Measurement

To accurately evaluate the impact of each paywall variant, Peptalk segmented their users into controlled cohorts. Users were randomly assigned to either a control group, which saw the apps existing paywall, or one of several test groups exposed to the new video paywalls. This randomized allocation is crucial in ensuring that observed differences in user behaviorsuch as drop-off rates and subscription conversionscan be confidently attributed to the paywall variants rather than external factors or selection bias. Tracking percentage changes in drop-off and premium uptake enabled the team to pinpoint the best-performing design reliably ([Source](https://www.kovalee.app/blog/a-b-testing-for-mobile-apps-what-it-is-and-how-we-use-it-to-boost-conversion-rates)).

### Impact of Video Format and Placement

The A/B testing revealed that video format and placement had nuanced effects on user engagement. Variants with an autoplay, full-screen video drew initial attention but caused a slight increase in early drop-offs, likely due to perceived intrusiveness. Conversely, paywalls featuring smaller, muted videos embedded alongside clear subscription benefits achieved higher conversion rates, balancing engagement without overwhelming the users. This suggested that while videos enhance the perceived value of premium upgrades, excessive prominence can deter users. Another insight was that contextual timing  presenting the video paywall after a user had completed specific app actions  further improved receptivity and conversion outcomes. Overall, Peptalk experienced a measurable revenue lift by deploying the variant that optimized this balance ([Source](https://www.kovalee.app/blog/a-b-testing-for-mobile-apps-what-it-is-and-how-we-use-it-to-boost-conversion-rates)).

### Lessons for Mobile App Developers

Peptalks case underscores several best practices for mobile app teams:

- **Systematic experimentation matters:** Rather than guessing which UI element might convert better, controlled A/B tests provide actionable data, reducing risk when deploying monetization changes.
- **Segment carefully:** Randomized assignment to control and variants ensures valid insights and makes results statistically robust.
- **Balance engagement and disruption:** Videos and rich media can boost appeal but must be integrated thoughtfully to avoid driving users away.
- **Context is key:** Timing of paywall presentation aligning with user behavior can enhance effectiveness.
- **Iterate continuously:** Monetization improvements often come from ongoing cycles of testing and refinement, not one-off changes.

By following such principles, mobile app developers can unlock incremental revenue growth while maintaining a positive user experience  exactly as Peptalk demonstrated with their video paywall A/B testing.

> **[IMAGE GENERATION FAILED]** Visual comparison of video paywall variants tested by Peptalk mobile app
>
> **Alt:** Illustration of mobile app video paywall variants showing autoplay fullscreen video and smaller embedded video formats
>
> **Prompt:** Create a side-by-side illustration of two mobile app paywall screen variants: one with a prominent autoplay fullscreen video and another with a smaller, muted embedded video alongside subscription benefits. Include simple user segmentation flow icon indicating randomized assignment to control and test groups. Use a clean, modern mobile UI style.
>
> **Error:** 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-2.5-flash-preview-image\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_input_token_count, limit: 0, model: gemini-2.5-flash-preview-image\nPlease retry in 18.731506457s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-2.5-flash-preview-image'}}, {'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_input_token_count', 'quotaId': 'GenerateContentInputTokensPerModelPerMinute-FreeTier', 'quotaDimensions': {'model': 'gemini-2.5-flash-preview-image', 'location': 'global'}}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '18s'}]}}


---
References:
- Peptalk Mobile App A/B Testing Case Study [Source](https://www.kovalee.app/blog/a-b-testing-for-mobile-apps-what-it-is-and-how-we-use-it-to-boost-conversion-rates)

## Tools and Technologies to Facilitate A/B Testing

Implementing effective A/B testing requires robust tools and technologies tailored to different project scopes and team capabilities. Today, a range of cloud-based platforms and emerging AI-powered solutions empower product managers, marketers, and analysts to run experiments efficiently, analyze results accurately, and optimize user experience.

### Overview of Popular Cloud-Based A/B Testing Tools

Leading cloud platforms such as **Firebase**, **Optimizely**, and **VWO (Visual Website Optimizer)** provide comprehensive environments for designing, launching, and measuring A/B tests across web and mobile channels. 

- **Firebase A/B Testing** integrates seamlessly with Google Analytics and supports mobile app experiments, allowing teams to test everything from UI changes to notification strategies in user segments. [Source](https://firebase.google.com/docs/ab-testing/case-studies)
- **Optimizely** offers an intuitive visual editor with strong support for multivariate testing, making it easy to experiment with complex hypotheses across digital products. Its mobile app testing capabilities are well-documented. [Source](https://www.optimizely.com/optimization-glossary/mobile-app-ab-testing/)
- **VWO** is favored for its extensive conversion optimization features, including heatmaps, session recordings, and built-in user behavior analytics, which complement its A/B testing functionality. [Source](https://vwo.com/blog/ab-testing-examples/)

### Integration with Analytics Platforms

These tools often integrate tightly with analytics platforms (like Google Analytics, Amplitude, or Mixpanel), enabling richer data insights beyond simple conversion metrics:

- **Deeper insights**: Linking experimentation data with user segmentation and behavioral analytics uncovers why a variant performs well or poorly.
- **Multivariate tests**: Analytics integration facilitates testing multiple variables simultaneously, offering granular control over feature combinations and their impact.
  
This synergy helps teams make data-driven decisions with confidence, moving from guesswork to precision optimization.

### DIY Approaches Versus Dedicated SaaS Offerings

Some organizations opt for DIY A/B testing by building custom solutions leveraging open-source frameworks or in-house analytics. While DIY approaches offer:

- **Pros**: Full customization, control over data privacy, no subscription costs.
- **Cons**: Significant development effort, complex statistical validation responsibilities, limited scalability.

In contrast, dedicated SaaS platforms provide:

- **Pros**: Easy setup, user-friendly interfaces, statistical rigor baked in, ongoing support.
- **Cons**: Subscription costs, potential vendor lock-in, less control over underlying data systems.

Choosing between these depends largely on team expertise, budget constraints, and the scale of experimentation.

### Emerging AI-Powered Experimentation Tools

A frontier in A/B testing technology is the use of **AI-powered tools** that automate hypothesis generation, segmentation, and outcome analysis. These platforms leverage machine learning to:

- Identify promising experiment variants faster by predicting user responses.
- Automatically segment users based on behavior patterns without manual definitions.
- Accelerate result interpretation by highlighting statistically significant effects and possible causal factors.

Though still evolving, these AI tools promise to reduce manual effort and unlock deeper insights from large, complex datasets, thus streamlining continuous experimentation in product development.

---

Modern A/B testing tools and technologies offer a spectrum of options adaptable to diverse teams and goals. Leveraging established cloud platforms with robust analytics integration, while exploring AI-enhanced experimentation, positions organizations to deliver superior digital experiences and informed product decisions.

[References: Firebase case studies, VWO blog, Optimizely glossary, Personizely blog on tools, Amplitude's AB testing tools review]

## Recap and Recommendations for Implementing Successful A/B Tests

Embarking on effective A/B testing starts best with small, well-defined experiments. Begin by formulating clear hypotheses and setting measurable goals that align with your business objectives. This focused approach helps isolate variables and evidence meaningful outcomes without overwhelming resources.

Patience is crucial. Allow your tests to run their full course to gather statistically significant data. Prematurely stopping tests risks biased or inconclusive results, potentially leading to costly decision mistakes. Resist the urge to draw quick conclusions; instead, rely on patience and data integrity.

Iterative testing is key to continuous improvement. Use insights from each experiment to refine user experiences and optimize business metrics incrementally. This cycle of hypothesis, testing, learning, and adjustment fosters innovation and ensures your strategies evolve with user behavior and market trends.

Importantly, every test outcome provides valuable lessonssuccesses and failures alike. Celebrate your wins, but also analyze failures to uncover hidden opportunities and avoid repeating mistakes. A mindset of continuous learning transforms A/B testing from a tactical tool into a strategic advantage.

For those eager to deepen their knowledge, tap into the vibrant A/B testing community and resources. Platforms like VWO, MailerLite, and Contentsquare offer compelling case studies and practical guides ([VWO](https://vwo.com/blog/ab-testing-examples/), [MailerLite](https://www.mailerlite.com/blog/ab-testing-examples), [Contentsquare](https://contentsquare.com/guides/ab-testing/examples/)). Additionally, exploring specialized tools and forums can accelerate your mastery and connect you with experts tackling similar challenges.

In summary, start small with clear goals, exercise patience, embrace iteration, learn from all results, and engage with the community. With these best practices, you can harness A/B testing to unlock impactful, data-driven growth.