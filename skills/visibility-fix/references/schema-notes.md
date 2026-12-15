# Schema notes (last checked 2026-12-15)

## Use
- Clinics: `MedicalClinic`; doctors: `Physician`; lab: `DiagnosticLab`; pharmacy: `Pharmacy`. All carry address, phone, opening hours.
- Other local businesses: the most specific `LocalBusiness` subtype.
- People: `Person` with real credentials. Courses: `Course`. Organisations: `Organization` with `sameAs` to real profiles.
- Link nodes with `@id` so one entity is described once.

## Know
- **FAQ rich results stopped appearing in Google Search on 2026-05-07** (the Search Console report and Rich Results Test support were also retired). FAQPage is still valid markup and Google can still read it, so existing markup need not be removed. Do not add it for a Google rich result benefit. Visible question-and-answer sections are still good for readers and answer engines.
- HowTo rich results were removed years ago; do not add HowTo markup for rich results.
- Never mark up content that is not visible on the page, ratings you cannot show, or reviews you wrote.
- Schema helps machines understand a page. It does not guarantee any rich result, ranking or citation.
- Google's doctor and clinic markup earns no special result card as far as we know; the value is clarity and consistency.

## Validate
validator.schema.org for syntax; Google's Rich Results Test for features it still supports. A passing validator does not mean the facts are right: compare with the claims ledger.
