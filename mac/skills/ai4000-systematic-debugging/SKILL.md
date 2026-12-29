---
name: ai4000-systematic-debugging
description: Trace a reproducible coding or integration failure to its actual cause before changing code.
---

Capture the exact failure, relevant versions, recent changes and reproduction. For multi-component failures inspect the boundary at which behavior diverges, logging only safe metadata. Confirm that diagnostic output is actually captured. Compare a working and failing case, including encoded/invisible characters when identifiers look equal. Form one falsifiable hypothesis and change one relevant variable. Reproduce the original failure after the fix and run the appropriate regression check. After two unsuccessful fix cycles return evidence and uncertainty to Hermes. Source: obra/superpowers systematic-debugging; condensed local adaptation.
