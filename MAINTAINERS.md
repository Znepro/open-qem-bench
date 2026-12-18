# Maintainers and disclosure

`open-qem-bench` is maintained by **ZNEPro**, which also develops one of the methods under test
(the ZNEPro mitigation API). This is a conflict of interest. The repository limits its effect by:

- using only datasets published by independent third parties, pinned by commit SHA;
- fixing metrics, tie tolerance, bootstrap settings and table formats in `common/` for every method;
- reporting wins, losses and ties for every method, including ZNEPro, in every report;
- inviting method authors to submit or review the adapter and settings for their own method.

Governance proposal (open choice): invite at least one external reviewer or maintainer who is not
affiliated with any participating method.
