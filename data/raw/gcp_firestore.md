- On this page
- [Free Tier usage](https://docs.cloud.google.com/firestore/quotas#free-tier-usage)
- [Limits](https://docs.cloud.google.com/firestore/quotas#limits)
  - [Databases](https://docs.cloud.google.com/firestore/quotas#databases)
  - [Collections, documents, and fields](https://docs.cloud.google.com/firestore/quotas#collections_documents_and_fields)
  - [Writes and transactions](https://docs.cloud.google.com/firestore/quotas#writes_and_transactions)
  - [Indexes](https://docs.cloud.google.com/firestore/quotas#indexes)
  - [Time-to-live (TTL)](https://docs.cloud.google.com/firestore/quotas#time-to-live_ttl)
  - [Export/Import](https://docs.cloud.google.com/firestore/quotas#exportimport)
  - [Security rules](https://docs.cloud.google.com/firestore/quotas#security_rules)

# Quotas and limits    Stay organized with collections      Save and categorize content based on your preferences.

Firestore uses quotas and system limits to help maintain fairness and
reduce spikes in resource use. Quotas and system limits restrict how much of a
resource your Google Cloud projects, folders, and organizations can use.

_Quotas_ have default values, but you can typically request
adjustments. _System limits_ are fixed values that can't be changed.

In most cases, if you try to use more of a resource than its quota or system
limit allows, the system blocks access, and your task fails.

For more information about quotas and system limits, see the
[Cloud Quotas overview](https://docs.cloud.google.com/docs/quotas/overview).

## Free Tier usage

Firestore offers a free tier that lets you get started with
Firestore at no cost. The free tier amounts are listed in the following
table.

Free tier amounts are applied daily and reset at midnight Pacific time.

The free tier applies to only one Firestore database per project.
The first database that is created in a project without a free tier database
will get the free tier. If the database with the free tier applied is deleted,
the next database created will receive the free tier.

[Standard edition](https://docs.cloud.google.com/firestore/quotas#standard-edition)[Enterprise edition](https://docs.cloud.google.com/firestore/quotas#enterprise-edition)

| Free tier | Quota |
| --- | --- |
| Stored data | 1 GiB |
| Document reads | 50,000 per day |
| Document writes | 20,000 per day |
| Document deletes | 20,000 per day |
| Outbound data transfer | 10 GiB per month |

| Free tier | Quota |
| --- | --- |
| Stored data | 1 GiB |
| Read units | 50,000 per day |
| Real-time update units | 50,000 per day |
| Write units | 40,000 per day |
| Outbound data transfer | 10 GiB per month |

The following operations and features don't include free usage.
You must [enable billing](https://docs.cloud.google.com/billing/docs/how-to/modify-project) to use these features:

- Managed deletes (TTL)
- PITR data
- Backup data
- Restore operations
- Clone operations

## Limits

The following tables show the limits that apply to
Firestore. These are hard limits unless otherwise noted.

### Databases

[Standard edition](https://docs.cloud.google.com/firestore/quotas#standard-edition)[Enterprise edition](https://docs.cloud.google.com/firestore/quotas#enterprise-edition)

| Limit | Details |
| --- | --- |
| Maximum number of databases per project | 100<br>You can<br>[contact support](https://docs.cloud.google.com/support-hub)<br>to request an increase to this limit. |
| Maximum number of<br> [customer-managed encryption keys (CMEK) databases](https://docs.cloud.google.com/firestore/docs/cmek)<br> per project | 0<br>By default the quota is 0 because this feature is behind an allowlist. <br>You can request to increase the quota by filling in [the CMEK access request form](https://docs.google.com/forms/d/e/1FAIpQLSfKs8wJf4IXu1NizvfyU2vT59JDbdPvkehMVZ2ab5l_aDLIIA/viewform?resourcekey=0-O15dlRFvA0JIDmh6VFUEcA). |

| Limit | Details |
| --- | --- |
| Maximum number of databases per project | 100<br>You can<br>[contact support](https://docs.cloud.google.com/support-hub)<br>to request an increase to this limit. |
| Maximum number of<br> [customer-managed encryption keys (CMEK) databases](https://docs.cloud.google.com/firestore/docs/cmek)<br> per project | 0<br>By default the quota is 0 because this feature is behind an allowlist. <br>You can request to increase the quota by filling in [the CMEK access request form](https://docs.google.com/forms/d/e/1FAIpQLSfKs8wJf4IXu1NizvfyU2vT59JDbdPvkehMVZ2ab5l_aDLIIA/viewform?resourcekey=0-O15dlRFvA0JIDmh6VFUEcA). |

### Collections, documents, and fields

[Standard edition](https://docs.cloud.google.com/firestore/quotas#standard-edition)[Enterprise edition](https://docs.cloud.google.com/firestore/quotas#enterprise-edition)

| Limit | Details |
| --- | --- |
| Constraints on collection IDs | - Must be valid UTF-8 characters<br>- Must be no longer than 1,500 bytes<br>- Cannot contain a forward slash (`/`)<br>- Cannot solely consist of a single period (`.`) or<br>   double periods (`..`)<br>- Cannot match the regular expression `__.*__` |
| Maximum depth of subcollections | 100 |
| Constraints on document IDs | - Must be valid UTF-8 characters<br>- Must be no longer than 1,500 bytes<br>- Cannot contain a forward slash (`/`)<br>- Cannot solely consist of a single period (`.`) or<br>   double periods (`..`)<br>- Cannot match the regular expression `__.*__`<br>- If you import Datastore entities into a<br>   Firestore database,<br>   numeric entity IDs are exposed as `__id[0-9]+__` |
| Maximum size for a document name | 6 KiB |
| Maximum size for a document | 1 MiB (1,048,576 bytes) |
| Constraints on field names | - Must be valid UTF-8 characters<br>- Cannot match the regular expression `__.*__` |
| Maximum size of a field name | 1,500 bytes |
| Constraints on field paths | - Must separate field names with a single period<br>   (`.`)<br>- May be passed as a dot-delimited (`.`) string of segments where each segment is either a simple field name or a quoted field name (defined below).<br>   <br> A simple field name is one where all of the following are true:<br> <br>- Contains only the characters `a-z`,<br>   `A-Z`, `0-9`, and underscore<br>   (`_`)<br>- Does not start with `0-9`<br> A quoted field name starts and ends with the backtick character (`````). For example, ``foo.`x&y``` refers to the `x&y` field nested under the `foo` field. To construct a field name with the backtick character, escape the backtick character with the backslash character (\\). For convenience, you can avoid quoted field names by passing the field path as a FieldPath object ( [for example, see JavaScript FieldPath](https://firebase.google.com/docs/reference/js/firestore_.fieldpath)). |
| Maximum size of a field path | 1,500 bytes |
| Maximum size of a field value | 1 MiB - 89 bytes (1,048,487 bytes) |
| Maximum depth of fields in a map or array | 20<br>Map and array fields add one level to the overall depth of an object. For example, the following object has a total depth of three levels:<br>```<br>{<br>  nested_map: {         #depth 1<br>    nested_array: [     #depth 2<br>      {<br>        foo: "bar"      #depth 3<br>      }<br>    ]<br>  }<br>}<br>      <br>``` |

| Limit | Details |
| --- | --- |
| Constraints on collection IDs | - Must be valid UTF-8 characters<br>- Must be no longer than 1,500 bytes<br>- Cannot contain a forward slash (`/`)<br>- Cannot solely consist of a single period (`.`) or<br>   double periods (`..`)<br>- Cannot match the regular expression `__.*__` |
| Maximum depth of subcollections | 100 |
| Constraints on document IDs | - Must be valid UTF-8 characters<br>- Must be no longer than 1,500 bytes<br>- Cannot contain a forward slash (`/`)<br>- Cannot solely consist of a single period (`.`) or<br>   double periods (`..`)<br>- Cannot match the regular expression `__.*__`<br>- If you import Datastore entities into a Firestore database,<br>   numeric entity IDs are exposed as `__id[0-9]+__` |
| Maximum size for a document name | 6 KiB |
| Maximum size for a document | 16 MiB (16,777,216 bytes) |
| Constraints on field names | - Must be valid UTF-8 characters<br>- Cannot match the regular expression `__.*__` |
| Maximum size of a field name | 1,500 bytes |
| Constraints on field paths | - Must separate field names with a single period<br>   (`.`)<br>- May be passed as a dot-delimited (`.`) string of segments where each segment is either a simple field name or a quoted field name (defined below).<br>   <br> A simple field name is one where all of the following are true:<br> <br>- Contains only the characters `a-z`,<br>   `A-Z`, `0-9`, and underscore<br>   (`_`)<br>- Does not start with `0-9`<br> A quoted field name starts and ends with the backtick character (`````). For example, ``foo.`x&y``` refers to the `x&y` field nested under the `foo` field. To construct a field name with the backtick character, escape the backtick character with the backslash character (\\). For convenience, you can avoid quoted field names by passing the field path as a FieldPath object ( [for example, see JavaScript FieldPath](https://firebase.google.com/docs/reference/js/firestore_.fieldpath)). |
| Maximum size of a field path | 1,500 bytes |
| Maximum size of a field value | 16 MiB - 89 bytes (16,777,127 bytes) |
| Maximum depth of fields in a map or array | 20<br>Map and array fields add one level to the overall depth of an object. For example, the following object has a total depth of three levels:<br>```<br>{<br>  nested_map: {         #depth 1<br>    nested_array: [     #depth 2<br>      {<br>        foo: "bar"      #depth 3<br>      }<br>    ]<br>  }<br>}<br>      <br>``` |

### Writes and transactions

[Standard edition](https://docs.cloud.google.com/firestore/quotas#standard-edition)[Enterprise edition](https://docs.cloud.google.com/firestore/quotas#enterprise-edition)

| Limit | Details |
| --- | --- |
| Maximum API request size | 18 MiB |
| The memory limit for a query | 128 MiB |
| Time limit for a transaction | 270 seconds, with a 60-second idle expiration time |
| Maximum number of field transformations that can be performed on a<br> single document in a `Commit` operation or in a<br> transaction | 500 |

| Limit | Details |
| --- | --- |
| Maximum API request size | 18 MiB |
| The memory limit for a query | 128 MiB |
| Time limit for a transaction | 270 seconds, with a 60-second idle expiration time |
| Maximum number of field transformations that can be performed on a<br> single document in a `Commit` operation or in a<br> transaction | 500 |

### Indexes

[Standard edition](https://docs.cloud.google.com/firestore/quotas#standard-edition)[Enterprise edition](https://docs.cloud.google.com/firestore/quotas#enterprise-edition)

| Limit | Details |
| --- | --- |
| Maximum number of composite indexes for a database | - 200 when you have not enabled billing for<br>   your Google Cloud project.<br>   <br>  <br>  If you need more quota, you must<br>   [enable billing for your Google Cloud project.](https://cloud.google.com/billing/docs/how-to/modify-project)<br>  <br>- 1000 when you enable billing for<br>   your Google Cloud project.<br>   <br>  <br>  You can<br>   [contact support](https://docs.cloud.google.com/support-hub)<br>   to request an increase to this limit. |
| Maximum number of single-field configurations for a database | - 200 when you have not enabled billing for<br>   your Google Cloud project.<br>   <br>  <br>  If you need more quota, you must<br>   [enable billing for your Google Cloud project.](https://cloud.google.com/billing/docs/how-to/modify-project)<br>  <br>- 1000 when you enable billing for your Google Cloud project.<br>   <br>One field level configuration<br>can contain multiple configurations for the same field. For example,<br>a single-field indexing exemption and a TTL policy on the same field<br>count as one field configuration towards the limit. |
| Maximum number of index entries for each document | 40,000<br>The number of index entries is the sum of the following for a document:<br>- The number of single-field index entries<br>- The number of composite index entries<br>To see how Firestore turns a document and a set of<br>indexes into index entries, see<br>[this index entry count example](https://docs.cloud.google.com/firestore/docs/concepts/index-overview#index_entries). |
| Maximum number of fields in a composite index | 100 |
| Maximum size of an index entry | 7.5 KiB<br>To see how Firestore calculates index entry size, see<br>[index entry size](https://docs.cloud.google.com/firestore/docs/storage-size#index-entry-size). |
| Maximum sum of the sizes of a document's index entries | 8 MiB<br>The total size is the sum of the following for a document:<br>The sum of the size of a document's single-field index entries<br>The sum of the size of a document's composite index entries |
| Maximum size of an indexed field value | 1500 bytes<br>Field values over 1500 bytes are truncated. Queries involving<br>truncated field values may return inconsistent results. |

| Limit | Details |
| --- | --- |
| Maximum number of indexes for a database | - 200 when you have not enabled billing for<br>   your Google Cloud project.<br>   <br>  <br>  If you need more quota, you must<br>   [enable billing for your Google Cloud project.](https://cloud.google.com/billing/docs/how-to/modify-project)<br>  <br>- 1000 when you enable billing for<br>   your Google Cloud project.<br>   <br>  <br>  You can<br>   [contact support](https://docs.cloud.google.com/support-hub)<br>   to request an increase to this limit. |
| Maximum number of index entries for each document | 40,000 |
| Maximum number of fields in an index | 100 |
| Maximum size of an index entry | 7.5 KiB<br>To see how Firestore calculates index entry size, see<br>[index entry size](https://docs.cloud.google.com/firestore/docs/storage-size#index-entry-size). |
| Maximum sum of the sizes of a document's index entries | 8 MiB |

### Time-to-live (TTL)

[Standard edition](https://docs.cloud.google.com/firestore/quotas#standard-edition)[Enterprise edition](https://docs.cloud.google.com/firestore/quotas#enterprise-edition)

| Limit | Details |
| --- | --- |
| Maximum number of TTL configurations for a database | 1000 |

| Limit | Details |
| --- | --- |
| Maximum number of TTL configurations for a database | 1000 |

### Export/Import

The following limits apply to [managed import and export operations](https://docs.cloud.google.com/firestore/docs/manage-data/export-import):

[Standard edition](https://docs.cloud.google.com/firestore/quotas#standard-edition)[Enterprise edition](https://docs.cloud.google.com/firestore/quotas#enterprise-edition)

| Limit | Details |
| --- | --- |
| Maximum total number of both export and import requests for a project allowed per minute | 20 |
| Maximum number of concurrent exports and imports | 50 |
| Maximum number of collection ID filters for export and import requests | 100 |

| Limit | Details |
| --- | --- |
| Maximum total number of both export and import requests for a project allowed per minute | 20 |
| Maximum number of concurrent exports and imports | 50 |
| Maximum number of collection ID filters for export and import requests | 100 |

### Security rules

[Standard edition](https://docs.cloud.google.com/firestore/quotas#standard-edition)[Enterprise edition](https://docs.cloud.google.com/firestore/quotas#enterprise-edition)

| Limit | Details |
| --- | --- |
| Maximum number of `exists()`, `get()`, and `getAfter()` calls per request | - 10 for single-document requests and query requests.<br>- 20 for multi-document reads, transactions,<br>   and batched writes. The previous limit of 10 also applies to each<br>   operation.<br>   <br>  <br>  For example, imagine you create a batched write request with<br>   3 write operations and that your security rules use 2 document<br>   access calls to validate each write. In this case, each write uses<br>   2 of its 10 access calls and the batched write request uses 6 of<br>   its 20 access calls.<br>   <br>  <br>Exceeding either limit results in a permission denied error.<br>Some document access calls may be cached,<br>and cached calls do not count towards the limits. |
| Maximum nested `match` statement depth | 10 |
| Maximum path length, in path segments, allowed within a set of nested<br> `match` statements | 100 |
| Maximum number of path capture variables allowed within a set of<br> nested `match` statements | 20 |
| Maximum function call depth | 20 |
| Maximum number of function arguments | 7 |
| Maximum number of `let` variable bindings per function | 10 |
| Maximum number of recursive or cyclical function calls | 0 (not permitted) |
| Maximum number of expressions evaluated per request | 1,000 |
| Maximum size of a ruleset | Rulesets must obey two size limits:<br> <br>- a 256 KB limit on the size of the ruleset text source<br>   published from the Firebase console or from the CLI using<br>   `firebase deploy`.<br>   <br>- a 250 KB limit on the size of the compiled ruleset that results<br>   when Firebase processes the source and makes it active on the<br>   back-end. |

| Limit | Details |
| --- | --- |
| Maximum number of `exists()`, `get()`, and `getAfter()` calls per request | - 10 for single-document requests and query requests.<br>- 20 for multi-document reads, transactions,<br>   and batched writes. The previous limit of 10 also applies to each<br>   operation.<br>   <br>  <br>  For example, imagine you create a batched write request with<br>   3 write operations and that your security rules use 2 document<br>   access calls to validate each write. In this case, each write uses<br>   2 of its 10 access calls and the batched write request uses 6 of<br>   its 20 access calls.<br>   <br>  <br>Exceeding either limit results in a permission denied error.<br>Some document access calls may be cached,<br>and cached calls do not count towards the limits. |
| Maximum nested `match` statement depth | 10 |
| Maximum path length, in path segments, allowed within a set of nested<br> `match` statements | 100 |
| Maximum number of path capture variables allowed within a set of<br> nested `match` statements | 20 |
| Maximum function call depth | 20 |
| Maximum number of function arguments | 7 |
| Maximum number of `let` variable bindings per function | 10 |
| Maximum number of recursive or cyclical function calls | 0 (not permitted) |
| Maximum number of expressions evaluated per request | 1,000 |
| Maximum size of a ruleset | Rulesets must obey two size limits:<br> <br>- a 256 KB limit on the size of the ruleset text source<br>   published from the Firebase console or from the CLI using<br>   `firebase deploy`.<br>   <br>- a 250 KB limit on the size of the compiled ruleset that results<br>   when Firebase processes the source and makes it active on the<br>   back-end. |

Was this helpful?