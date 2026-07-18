---
name: amazon-listing-optimizer
description: Amazon listing creation and optimization for the shared Amazon operations system. Use when Codex needs to create or improve Amazon listings, audit title/bullets/description/search coverage, plan A+ Content, backend search terms, listing images, or search-ranking improvements for Amazon AU or other marketplaces. Absorbs only the requested Nexscope Listing Optimization frameworks while keeping product-selection and ads evidence connected through amazon-agent-orchestrator.
---

# Amazon Listing Optimizer

Use this skill for Amazon listing work that turns product-selection and advertising evidence into marketplace-ready copy and conversion assets. Default marketplace is `AU` when no marketplace is provided.

Raw listing copy, keywords, backend terms, A+ module copy, and image text should match the target marketplace language. Operator explanations may be Chinese when the user is Chinese.

## Nexscope Fusion Boundary

Use these Nexscope Amazon-Skills only as supporting listing frameworks:

- `amazon-listing-optimization`: create or optimize title, bullets, description, and keyword coverage with an 8-dimension audit.
- `amazon-a-plus-content`: plan A+ module sequence, persuasive copy, comparison chart, image briefs, and brand story.
- `amazon-backend-keywords`: build deduplicated backend search terms within the 250-byte Seller Central limit.
- `amazon-search-optimization`: connect listing fields to Amazon search relevance, indexing, rank support, and conversion signals.
- `amazon-listing-images`: create product image shot lists, infographic requirements, lifestyle scenes, and mobile-first image notes.

Do not absorb other Nexscope Amazon-Skills into this project unless the user explicitly expands scope.

## Operating Convergence

Treat this skill as the Listing face of one Amazon operations system coordinated by `amazon-agent-orchestrator`.

- Product selection provides target customer, positioning, VOC pain points, differentiators, compliance notes, and priority keywords.
- Ads provides converting search terms, expensive irrelevant terms, CPC pressure, and keyword intent classes.
- Listing returns keyword coverage, copy assets, A+ and image requirements, conversion risks, and search-indexing gaps back to Product and Ads.

Do not make independent go/no-go product decisions here. Escalate opportunity or margin questions back to `au-product-selection`, and campaign/bid questions back to `amazon-ads-optimizer`.

## Workflow

1. Identify the mode: `create`, `optimize`, `audit`, `a_plus`, `backend_terms`, `image_brief`, or `search_optimization`.
2. Gather available evidence: ASIN/URL, marketplace, product facts, keyword list, competitor ASINs, Product selection report, Ads search-term evidence, and review/VOC findings.
3. Read `references/listing-output-contract.md` before generating a final artifact.
4. Prioritize keywords by placement: title, bullets, description/A+, backend terms, and excluded terms.
5. Produce a ready-to-use listing first, then the diagnostic evidence and recommendations.
6. Mark unsupported search volume, competitor, review, or conversion claims as `hypothesis` or `data_insufficient`.

## Required Behavior

- Keep competitor brand terms out of listing copy and backend terms unless the user explicitly confirms legal approval.
- Keep backend terms deduplicated and within 250-byte limit.
- Preserve the target marketplace language for customer-facing copy.
- Use VOC pain points to shape benefits, but do not repeat negative language directly in customer-facing copy.
- Separate copy changes from seller action items such as new photos, A+ assets, pricing, coupons, or review-building.

## References

Read `references/listing-output-contract.md` before producing final listing, audit, A+, backend keyword, image, or search-optimization outputs.
