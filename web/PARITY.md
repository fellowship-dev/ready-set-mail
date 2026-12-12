# Dashboard v2: parity checklist

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md).

## 0. Global conventions (apply everywhere)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#0-global-conventions-apply-everywhere).

## 1. Pre-auth / unauthenticated screens

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#1-pre-auth--unauthenticated-screens).

### 1.1 Route `#/invite/:token` (AcceptInvite) - rendered BEFORE auth gate

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#11-route-invitetoken-acceptinvite---rendered-before-auth-gate).

### 1.2 Route `#/reset/:token` (ResetPassword) - rendered BEFORE auth gate

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#12-route-resettoken-resetpassword---rendered-before-auth-gate).

### 1.3 Startup loader (AuthGate, while `/api/auth/status` pending)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#13-startup-loader-authgate-while-apiauthstatus-pending).

### 1.4 AuthGate main form

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#14-authgate-main-form).

## 2. App shell (`App.tsx`)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#2-app-shell-apptsx).

## 3. Overview - `#/`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#3-overview---).

## 4. Add domain - `#/add`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#4-add-domain---add).

## 5. Bulk import - `#/bulk-import` (orphan route, no inbound link)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#5-bulk-import---bulk-import-orphan-route-no-inbound-link).

## 6. CT discover - `#/ct-discover` (orphan route)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#6-ct-discover---ct-discover-orphan-route).

## 7. Email check - `#/check`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#7-email-check---check).

## 8. Domain detail - `#/domains/:id`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#8-domain-detail---domainsid).

## 9. Domain settings - `#/domains/:id/settings`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#9-domain-settings---domainsidsettings).

## 10. Explore sources - `#/domains/:id/explore`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#10-explore-sources---domainsidexplore).

## 11. Anomalies - `#/domains/:id/anomalies`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#11-anomalies---domainsidanomalies).

## 12. Report browser - `#/domains/:id/reports`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#12-report-browser---domainsidreports).

## 13. Report detail (single day) - `#/domains/:id/reports/YYYY-MM-DD`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#13-report-detail-single-day---domainsidreportsyyyy-mm-dd).

## 14. Team / invites - `#/team`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#14-team--invites---team).

## 15. Audit log - `#/audit`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#15-audit-log---audit).

## 16. Onboarding wizard - `#/setup`, `#/onboarding*`, `#/domains/:id/setup[/:step]` (full-screen, 480px card)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#16-onboarding-wizard---setup-onboarding-domainsidsetupstep-full-screen-480px-card).

## 17. SPF flatten wizard - `#/domains/:id/spf-flatten` (full-screen)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#17-spf-flatten-wizard---domainsidspf-flatten-full-screen).

## 18. MTA-STS wizard - `#/domains/:id/mta-sts` (full-screen)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#18-mta-sts-wizard---domainsidmta-sts-full-screen).

## 19. DMARC graduation wizard - `#/domains/:id/dmarc-wizard` (full-screen)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#19-dmarc-graduation-wizard---domainsiddmarc-wizard-full-screen).

## 20. PDF export (Overview) - `components/PdfReport.ts` + `utils/pdfRecommendations.ts`

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#20-pdf-export-overview---componentspdfreportts--utilspdfrecommendationsts).

## 21. New in v2 (not in the Preact dashboard)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#21-new-in-v2-not-in-the-preact-dashboard).

## Follow-ups from #111 (hosted intake and records)

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#follow-ups-from-111-hosted-intake-and-records).

## Gaps

[Read in the Ready Set Mail wiki](../openwiki/handbook/web/PARITY.md#gaps).
