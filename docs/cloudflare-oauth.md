# Cloudflare connections: OAuth and pasted tokens

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md).

## Operator setup

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#operator-setup).

### 1. Encryption key (always)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#1-encryption-key-always).

### 2. Register the OAuth client with Cloudflare (Max only: publishing is irreversible)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#2-register-the-oauth-client-with-cloudflare-max-only-publishing-is-irreversible).

## Configuration

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#configuration).

### Testing

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#testing).

## How it works

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#how-it-works).

## First run: import, proof and accounts

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#first-run-import-proof-and-accounts).

### How a zone proves ownership

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#how-a-zone-proves-ownership).

### A zone proof is re-checked

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#a-zone-proof-is-re-checked).

### The way back: Prove again

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#the-way-back-prove-again).

### Proofs from release 2.0.0

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#proofs-from-release-200).

### What an eviction does

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#what-an-eviction-does).

### Several Cloudflare accounts

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#several-cloudflare-accounts).

## API

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#api).

### `GET /api/cloudflare/connections`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#get-apicloudflareconnections).

### Add a pasted token: `POST /api/cloudflare/connections`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#add-a-pasted-token-post-apicloudflareconnections).

### `PUT /api/cloudflare/connections/:id/token`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#put-apicloudflareconnectionsidtoken).

### `DELETE /api/cloudflare/connections/:id`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#delete-apicloudflareconnectionsid).

### `GET /api/cloudflare/connections/:id` → `{ "connection": {…} }`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#get-apicloudflareconnectionsid---connection--).

### `GET /api/cloudflare/connections/:id/zones`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#get-apicloudflareconnectionsidzones).

### `PUT /api/cloudflare/connections/:id/zones`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#put-apicloudflareconnectionsidzones).

### OAuth

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#oauth).

### `PUT /api/domains/:id/connection`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#put-apidomainsidconnection).

### Errors the UI should handle on any DNS action

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#errors-the-ui-should-handle-on-any-dns-action).

### `POST /api/cloudflare/connections/:id/import` · `GET /api/cloudflare/suggestions`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#post-apicloudflareconnectionsidimport--get-apicloudflaresuggestions).

### Suggested UI flow

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#suggested-ui-flow).

## Self-host and the relay

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#self-host-and-the-relay).

## Rotating TOKEN_ENCRYPTION_KEY

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/cloudflare-oauth.md#rotating-token_encryption_key).
