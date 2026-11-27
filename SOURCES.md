# Sources

## The text

[laws.gov.tt](https://laws.gov.tt/ttdll-web/revision/list), the Digital Legislative Library of the Law Revision Commission (Office of the Attorney General and Ministry of Legal Affairs, Trinidad and Tobago). Each Chapter's page lists its versions ("as at December 31st 2016 2006 Revised Edition" ... "as at December 31st 2004", earlier Revised Editions, the original Act) and its amending laws; "Recent Updates" lists the later unofficial updates. The PDFs are stamped "UNOFFICIAL VERSION".

- Catalogue retrieved 2026-10-28; 4659 PDFs used (sha256 in `data/pdf-sha256.tsv`; every version with its download address in `data/versions.csv`).
- No terms of use page; the footer says "All Rights Reserved".

## Legal basis for reuse

Copyright Act, Chap. 82:80 (as in the laws.gov.tt Recent Update of that Chapter), section 7 ("Subject matter not protected"):

> 7. (1) Notwithstanding the provisions of sections 5 and 6, but subject to subsection (2), no protection shall extend under this Act to—
> (a) any idea, procedure, system, method of operation, concept, principle, discovery or mere data, even if expressed, described, explained, illustrated or embodied in a work;
> (b) any official text of a legislative, administrative or legal nature, as well as any official translation thereof; or
> (c) political speeches and speeches delivered in the course of legal proceedings.
> (2) Collections of texts or speeches referred to in subsection (1)(b) or (c), whether in machine readable or other form, shall be protected as works provided that such collections are original by reason of the selection, co-ordination or arrangement of their contents.

The texts of the laws are therefore not protected. The Revised Edition as a collection may be (s. 7(2)); this repository keeps the wording and the laws' own structure, in its own arrangement (one file per unit, one commit per change), and does not reproduce the PDFs' page layout. The repository is private; confirm this reading before making it public.

## Not used

The original Acts and Ordinances (available on laws.gov.tt for many Chapters); the older Revised Editions that are scans without a text layer (listed in `data/issues.csv`, not OCR'd); the amending Acts and Legal Notices themselves (linked from each Chapter's page).

## Acts as passed

- https://www.ttparliament.org/publications/acts-of-parliament/ : the Acts as assented to (PDF per Act, with date of assent and Gazette reference). robots.txt disallows only /wp-admin/; fetched one request at a time, 1.5 s apart.
