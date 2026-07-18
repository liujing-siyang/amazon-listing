# Listing Output Contract

Use this contract for Amazon listing outputs in the shared Amazon operations system.

## Required Fields

- `ready_to_use_listing`: title, five bullets, description, and optional short description formatted for Seller Central.
- `keyword_coverage_report`: target keyword placement across title, bullets, description, A+ copy, and backend terms.
- `eight_dimension_audit`: title, bullets, images, A+ content, description, pricing, reviews, and SEO/search coverage.
- `backend_search_terms`: deduplicated backend search term string with byte count and excluded terms.
- `a_plus_plan`: module sequence, customer problem, message goal, copy draft, image need, and comparison-chart notes.
- `image_brief`: main image, infographic, lifestyle, scale, use-case, package, and mobile-readability requirements.
- `search_optimization_notes`: indexing targets, rank-support terms, irrelevant terms, and Ads/Product feedback loops.
- `evidence_chain`: Product, Ads, review/VOC, keyword, competitor, user-file, and cited web evidence used.
- `risks_and_gaps`: missing product facts, unsupported keyword estimates, compliance concerns, copy claims requiring proof, and assets still needed.

## Backend Terms

Backend search terms must stay within the 250-byte Seller Central limit. Deduplicate singular/plural, punctuation variants, repeated words, competitor brands, ASINs, prohibited claims, and terms already well covered in title or bullets when space is tight.

Report:
- final backend term string
- byte count
- included term rationale
- excluded terms and why each was excluded

## Operating Rules

- Customer-facing copy must match the target marketplace language.
- Diagnostic explanations may be Chinese when the user is Chinese.
- Competitor brand terms may appear in analysis but must not be placed in customer-facing copy or backend terms without explicit approval.
- Product-selection verdicts stay in `au-product-selection`; Ads bid and budget decisions stay in `amazon-ads-optimizer`.
- Listing recommendations should feed back to the Amazon operations system with copy gaps, indexing gaps, image needs, A+ needs, and conversion-risk notes.

## Output Order

1. Ready-to-use listing.
2. Backend search terms.
3. A+ plan and image brief.
4. Keyword coverage and 8-dimension audit.
5. Evidence, risks, gaps, and handoff notes for Product and Ads.
