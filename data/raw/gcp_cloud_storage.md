# Quotas & limits    Stay organized with collections      Save and categorize content based on your preferences.

- On this page
- [Buckets](https://docs.cloud.google.com/storage/quotas#buckets)
- [Objects](https://docs.cloud.google.com/storage/quotas#objects)
- [Rapid Cache](https://docs.cloud.google.com/storage/quotas#rapid-cache)
- [Managed folders](https://docs.cloud.google.com/storage/quotas#managed-folders)
- [JSON API requests](https://docs.cloud.google.com/storage/quotas#json-requests)
- [XML API requests](https://docs.cloud.google.com/storage/quotas#requests)
- [HMAC keys for service accounts](https://docs.cloud.google.com/storage/quotas#hmac-keys)
- [Inventory reports](https://docs.cloud.google.com/storage/quotas#inventory-reports)
- [Storage Intelligence](https://docs.cloud.google.com/storage/quotas#storage-intelligence)
- [Storage batch operations jobs](https://docs.cloud.google.com/storage/quotas#batch-operations-jobs)
  - [Concurrent storage batch operations jobs](https://docs.cloud.google.com/storage/quotas#concurrent-batch-operations-jobs)
  - [Rate quotas](https://docs.cloud.google.com/storage/quotas#rate-quotas)
  - [Queue limits](https://docs.cloud.google.com/storage/quotas#queue-limits)
- [Cloud Storage MCP server](https://docs.cloud.google.com/storage/quotas#gcs-mcp)
- [Bandwidth](https://docs.cloud.google.com/storage/quotas#bandwidth)

Cloud Storage uses quotas and system limits to help maintain fairness and
reduce spikes in resource use. Quotas and system limits restrict how much of a
resource your Google Cloud projects, folders, and organizations can use.

_Quotas_ have default values, but you can typically request
adjustments. _System limits_ are fixed values that can't be changed.

In most cases, if you try to use more of a resource than its quota or system
limit allows, the system blocks access, and your task fails.

Quotas and system limits are subject to change. For more information, see the
[Cloud Quotas overview](https://docs.cloud.google.com/docs/quotas/overview).

## Buckets

| Limit | Value | Notes |
| --- | --- | --- |
| Maximum [bucket name](https://docs.cloud.google.com/storage/docs/buckets#naming) size | 63 characters | If the name contains a dot (.), the limit is 222 characters. |
| Maximum bucket creation and deletion rate per project | Approximately one request every two seconds | Plan on fewer buckets and more objects in most cases. For example,<br>a common design choice is to use one bucket per user of your project.<br>However, if you're designing a system that adds many users per second,<br>then design for many users in one bucket (with appropriate<br>[permissions](https://docs.cloud.google.com/storage/docs/access-control/iam)) so that<br>the bucket creation rate limit doesn't become a bottleneck.<br>Highly available applications shouldn't depend on bucket creation,<br>deletion, or list operations in the critical path of their application.<br>Bucket names are part of a centralized and global namespace: any<br>dependency on this namespace creates a single point of failure for your<br>application. If a location is temporarily unavailable, the bucket list<br>operation might return only a partial list of buckets. Due to these<br>considerations and the bucket creation/deletion limit, the recommended<br>practice for highly available services on Cloud Storage is to<br>pre-create all the buckets necessary. |
| Maximum bytes of data that can be stored across all the<br>zonal buckets per project, per zone<br>This limit only applies to buckets that use<br>[Rapid Bucket](https://docs.cloud.google.com/storage/docs/rapid/rapid-bucket). | 1 TB default limit, but might be lower or higher based on your<br> project's billing account history | For more information about zonal buckets, see<br>[Rapid Bucket](https://docs.cloud.google.com/storage/docs/rapid/rapid-bucket). |
| Maximum [bucket restoration](https://docs.cloud.google.com/storage/docs/use-soft-deleted-buckets) rate per project | Approximately one request every two seconds |  |
| Maximum rate of bucket metadata updates per bucket | One update per second | Rapid updates to a single bucket (for example, changing the CORS<br> configuration) might result in throttling errors. |
| Maximum [CORS configuration](https://docs.cloud.google.com/storage/docs/cross-origin) rules and size per bucket | 100 rules, up to 64 KiB | A CORS configuration can contain at most 100 rules and can't exceed<br> 64 KiB in total size. |
| Maximum number of principals that can be granted IAM<br> roles per bucket | 1,500 principals for all IAM roles<br>100 principals for [legacy IAM roles](https://docs.cloud.google.com/storage/docs/access-control/iam#acls) | See [Principal types](https://docs.cloud.google.com/storage/docs/access-control/iam#identities) for more information. |
| Maximum number of [notification configurations](https://docs.cloud.google.com/storage/docs/pubsub-notifications)<br> per bucket | 100 total notification configurations<br>10 Eventarc notification configurations | A bucket can have up to 100 total notification configurations across all types, including a maximum of 10 Eventarc notification configurations. |
| Maximum number of concurrent bucket relocations supported from the same location within a project | 30 buckets | See [Bucket relocation](https://docs.cloud.google.com/storage/docs/bucket-relocation/overview) for more information. |
| Maximum number of [Pub/Sub notification configurations](https://docs.cloud.google.com/storage/docs/pubsub-notifications#notification-configs)<br> set to trigger for a specific event | 10 notification configurations |  |
| Maximum number of custom attributes in a [Pub/Sub notification configuration](https://docs.cloud.google.com/storage/docs/pubsub-notifications#notification-configs) | 5 custom attributes | Each custom attribute key can be up to 256 bytes, and each value can be up to 1,024 bytes. |
| Maximum retention period that can be set for [Bucket Lock](https://docs.cloud.google.com/storage/docs/bucket-lock) | 3,155,760,000 seconds (100 years) |  |
| Maximum [soft delete retention duration](https://docs.cloud.google.com/storage/docs/soft-delete#retention-duration) | 90 days |  |
| Maximum number of lifecycle rules when using<br> [Object Lifecycle Management](https://docs.cloud.google.com/storage/docs/lifecycle) on a bucket | 1,000 | For existing buckets with more than 1,000 rules, you can update the lifecycle configuration as long as the rule count doesn't increase. The [XML API](https://docs.cloud.google.com/storage/docs/xml-api/put-bucket-metadata#lifecycle-body) retains its 100-rule limit. |
| Maximum number of prefixes and suffixes in total when using<br> [`matchesPrefix` and `matchesSuffix` lifecycle conditions](https://docs.cloud.google.com/storage/docs/lifecycle#matchesprefix-suffix) across all rules on a bucket. | 1,000 | If an existing bucket has more than 1,000 combined prefixes and suffixes, you must reduce the total count to 1,000 or fewer when updating its lifecycle configuration. For information about Object Lifecycle Management, see [Object Lifecycle Management](https://docs.cloud.google.com/storage/docs/lifecycle). |

## Objects

| Limit | Value | Notes |
| --- | --- | --- |
| Maximum [object](https://docs.cloud.google.com/storage/docs/objects) size | 5 TiB | This limit applies regardless of write method, including<br>[object composition](https://docs.cloud.google.com/storage/docs/composite-objects),<br>[resumable uploads](https://docs.cloud.google.com/storage/docs/resumable-uploads), and<br>[multipart uploading](https://docs.cloud.google.com/storage/docs/multipart-uploads). |
| Maximum combined size of all [custom metadata](https://docs.cloud.google.com/storage/docs/metadata#custom-metadata) keys and<br> values per object | 8 KiB |  |
| Maximum [object name](https://docs.cloud.google.com/storage/docs/objects#naming) size for objects in a flat namespace bucket | 1024 bytes (UTF-8 encoded) |  |
| Maximum [object name](https://docs.cloud.google.com/storage/docs/objects#naming) size for objects in a hierarchical namespace enabled bucket | **Folder name**: 512 bytes (UTF-8 encoded)<br>**Base name**: 512 bytes (UTF-8 encoded) |  |
| Maximum rate of writes to the same object name | One write per second | Writing to the same object name at a rate above the limit<br> might result in throttling errors. For more information,<br> see [Object immutability](https://docs.cloud.google.com/storage/docs/objects#immutability). |
| Maximum rate of object metadata updates to a single object | One update per second | Updating object metadata at a rate above the limit might<br> result in throttling errors. |
| Maximum rate of object writes in a bucket | Unlimited | Includes uploading, updating, and deleting objects. Buckets<br> initially support roughly 1,000 writes per second and then<br> [scale as needed](https://docs.cloud.google.com/storage/docs/request-rate). |
| Maximum rate of object reads in a bucket | Unlimited | Includes reading object data, reading object metadata, and<br> listing objects. Buckets<br> initially support roughly 5,000 object reads per second and then<br> [scale as needed](https://docs.cloud.google.com/storage/docs/request-rate). However, note<br> that there are [bandwidth limits](https://docs.cloud.google.com/storage/quotas#bandwidth). |
| Maximum number of [access control list entries (ACLs)](https://docs.cloud.google.com/storage/docs/access-control/lists) | 100 ACLs per object | For more information, see<br> [ACL scopes](https://docs.cloud.google.com/storage/docs/access-control/lists#scopes). |
| Maximum number of [source objects in an object composition](https://docs.cloud.google.com/storage/docs/composite-objects) | 32 objects in a single compose request |  |
| Maximum number of components that make up a [composite object](https://docs.cloud.google.com/storage/docs/composite-objects) | Unlimited | While there is no limit to the number of components that make up a<br> composite object, the `componentCount` metadata associated<br> with a composite object saturates at 2,147,483,647, and the<br> final composite object must adhere to the 5 TiB size<br> limit that applies to all objects in Cloud Storage. |
| Maximum retention time that can be set for [Object Retention Lock](https://docs.cloud.google.com/storage/docs/object-lock) | 3,155,760,000 seconds (100 years) from the current date and time |  |
| Maximum initial queries per second (QPS) limits for reading and writing objects in buckets with [hierarchical namespace enabled](https://docs.cloud.google.com/storage/docs/hns-overview) | Up to 8 times higher QPS compared to buckets without hierarchical namespace enabled | For information about optimizing performance when working with folders, see [Folder management.](https://docs.cloud.google.com/storage/docs/hns-buckets-best-practices#folder-management) |
| Maximum [contexts](https://docs.cloud.google.com/storage/docs/object-contexts) per object | 50 |  |
| Maximum combined size of all object context keys and values per object | 25 KiB (UTF-8 encoded) |  |
| Maximum length of an object context key | 256 bytes (UTF-8 encoded) |  |
| Maximum length of an object context value | 256 bytes (UTF-8 encoded) |  |

## Rapid Cache

| Limit | Value | Notes |
| --- | --- | --- |
| Maximum [Rapid Cache](https://docs.cloud.google.com/storage/docs/rapid/rapid-cache) cache size | 1 PiB | The cache size automatically scales up or down to the amount of<br>data stored in the cache, up to a maximum of 1 PiB. The cache size is<br>equal to the amount of data ingested into the cache minus the amount of<br>data evicted. For example, if a workload ingests 100 GiB of data,<br>the cache size will grow to 100 GiB. If 50 GiB of data is subsequently<br>evicted, the cache size will reduce to 50 GiB.<br>Your cache size limit might be lower based on your project's<br>billing account history. If resources are limited, cache creations<br>can be halted or existing caches can stop growing and evict data on a<br>least recently used (LRU) algorithm to make room for new data.<br>You can request an increase of cache storage beyond 1 PiB by<br>contacting your Technical Account Manager or Google representative. |
| Maximum [Rapid Cache](https://docs.cloud.google.com/storage/docs/rapid/rapid-cache)<br> data usage bandwidth limit per-project, per-zone | 20 Tbps | The cache bandwidth limit automatically scales according to<br>the amount of data stored in the cache at a rate of<br>20 Gbps per 1 TiB of data, with a base value of 100 Gbps.<br>You can increase the starting or total amount of cache bandwidth<br>by increasing the amount of data stored in the cache or creating more<br>caches in a zone. You can also request increasing the rate of bandwidth<br>by contacting your Technical Account Manager or Google representative.<br>The cache bandwidth limit is separate from your project's<br>[maximum bandwidth quota](https://docs.cloud.google.com/storage/quotas#bandwidth). Reading<br>data from the cache counts towards the cache bandwidth limit until the<br>limit is reached, at which point data reads begin counting towards the<br>project's bandwidth quota. Cache misses don't count towards the cache<br>bandwidth limit.<br>Because the cache bandwidth limit applies on a per-project,<br>per-zone basis, traffic from caches within the same project and<br>zone count towards a common cache bandwidth limit, even if the caches<br>are created for different buckets. For example, say Cache A is created<br>in the zone `us-east1-b` for the bucket<br>`example-bucket-1`, which is located in the project<br>`my-project`. Cache B is created in<br>`us-east1-b` for `example-bucket-2`, which is also<br>located in `my-project`. Because Cache A and<br>Cache B are both located in `us-east1-b` and<br>`my-project`, traffic for both caches count towards the<br>same cache bandwidth limit. |
| Maximum number of<br> [Rapid Cache](https://docs.cloud.google.com/storage/docs/rapid/rapid-cache) caches<br> being created concurrently per project, per zone | 20 caches | The maximum number of caches that can be in the<br>`creating` state at a given time. |

## Managed folders

| Limit | Value | Notes |
| --- | --- | --- |
| Maximum [managed folder name](https://docs.cloud.google.com/storage/docs/managed-folders#managed_folder_names) size | 1024 bytes (UTF-8 encoded) |  |
| Maximum number of managed folders in a Cloud Storage bucket | Unlimited |  |
| Maximum [managed folder nesting limit](https://docs.cloud.google.com/storage/docs/managed-folders#managed_folder_names) | 15 |  |
| Maximum rate of [IAM policy](https://docs.cloud.google.com/storage/docs/managed-folders#managed-folder-iam)<br> updates per managed folder | One update per second |  |
| Maximum number of principals that can be granted IAM<br> roles per managed folder | 1,500 principals for all IAM roles | The number of principals granted an IAM role on a<br> managed folder doesn't count towards the maximum number of principals<br> that can be granted an IAM role on the bucket containing<br> the managed folder, parent managed folders, or child managed folders. |

## JSON API requests

| Limit | Value | Notes |
| --- | --- | --- |
| Maximum total request payload of a [batch request](https://docs.cloud.google.com/storage/docs/batch) | Less than 10 MiB | Don't include more than 100 calls in a single request. |
| Maximum size of an object listing [glob pattern](https://docs.cloud.google.com/storage/docs/json_api/v1/objects/list#matchGlob) | 1024 bytes in UTF-8 encoding |  |

## XML API requests

| Limit | Value | Notes |
| --- | --- | --- |
| Maximum combined size of request URL and HTTP headers | 16 KiB |  |
| Maximum number of buckets that can be returned when listing buckets | 1,000 buckets | The XML API returns buckets lexicographically by name. |
| Maximum number of parts in a [multipart upload](https://docs.cloud.google.com/storage/docs/multipart-uploads) | 10,000 parts | The object assembled from these parts must adhere to the<br> 5 TiB size limit that applies to all objects in<br> Cloud Storage. |
| Maximum size of an individual part in a [multipart upload](https://docs.cloud.google.com/storage/docs/multipart-uploads) | 5 GiB |  |
| Minimum size of an individual part in a [multipart upload](https://docs.cloud.google.com/storage/docs/multipart-uploads) | 5 MiB | There is no minimum size limit on the last part of a multipart<br> upload. As a result, this limit is not enforced at the time a part<br> is uploaded, but is instead enforced at the time you attempt to<br> [complete the\<br> upload](https://docs.cloud.google.com/storage/docs/xml-api/post-object-complete). |
| Maximum length of time a [multipart upload](https://docs.cloud.google.com/storage/docs/multipart-uploads)<br> and its uploaded parts can remain unfinished or idle in a bucket | Unlimited |  |
| Maximum number of different [multipart uploads](https://docs.cloud.google.com/storage/docs/multipart-uploads)<br> that can simultaneously occur for an object | Unlimited |  |
| Maximum length of time to complete a [resumable upload session](https://docs.cloud.google.com/storage/docs/resumable-uploads) | 7 days | The length of time is measured starting from the resumable upload<br> being initiated. |

## HMAC keys for service accounts

There is a limit of at most 10 [HMAC keys](https://docs.cloud.google.com/storage/docs/authentication/hmackeys) per service account. Deleted keys
don't count towards this limit.

## Inventory reports

There is a limit of at most 100 [inventory report configurations](https://docs.cloud.google.com/storage/docs/insights/inventory-reports#inventory-reports-overview) per source
bucket.

## Storage Intelligence

Storage Intelligence enforces rate quotas on [Intelligence Findings](https://docs.cloud.google.com/storage/docs/json_api/v1/intelligenceFindings) requests.

The following table lists the metric, API methods, and default limit for the quota:

| Metric | API methods | Default limit |
| --- | --- | --- |
| `storage.googleapis.com/intelligence_findings_requests` | - `projects.locations.intelligenceFindings.get` (`GetIntelligenceFinding`)<br>- `projects.locations.intelligenceFindings.list` (`ListIntelligenceFindings`)<br>- `projects.locations.intelligenceFindings.summarize` (`SummarizeIntelligenceFindings`)<br>- `projects.locations.intelligenceFindings.revisions.get` (`GetIntelligenceFindingRevision`)<br>- `projects.locations.intelligenceFindings.revisions.list` (`ListIntelligenceFindingRevisions`) | 600 requests per minute per project |

## Storage batch operations jobs

This section describes the limits and quotas for storage batch operations jobs.

### Concurrent storage batch operations jobs

The following table describes the limit for concurrent in-progress
[`jobs`](https://docs.cloud.google.com/storage/docs/storagebatchoperations/reference/rest/v1/projects.locations.jobs):

| Limit type | Limit | Applies to |
| --- | --- | --- |
| Concurrent jobs on a single bucket | 100 | Per project per location |
| Concurrent dry-run jobs on a single bucket | 100 | Per project per location |
| Concurrent jobs on multiple buckets | 5 | Globally per project |
| Concurrent dry-run jobs on multiple buckets | 5 | Globally per project |
| Concurrent bucket operations | 50 buckets | Per job on multiple buckets per location |

### Rate quotas

Storage batch operations enforces rate quotas on requests.

The following table lists the metric, API methods, and default limits for each quota:

| Metric | API methods | Default limits |
| --- | --- | --- |
| `storagebatchoperations.googleapis.com/api-requests` | - `storagebatchoperations.jobs.create`<br>- `storagebatchoperations.jobs.get`<br>- `storagebatchoperations.jobs.list`<br>- `storagebatchoperations.jobs.cancel`<br>- `storagebatchoperations.jobs.delete`<br>- `storagebatchoperations.jobs.bucketOperations.get`<br>- `storagebatchoperations.jobs.bucketOperations.list`<br>- `storagebatchoperations.operations.get`<br>- `storagebatchoperations.operations.list`<br>- `storagebatchoperations.operations.cancel`<br>- `storagebatchoperations.operations.delete` | 1200 requests per minute per project |

### Queue limits

You can queue multiple storage batch operations jobs. The system enforces the following rate limits when you queue jobs:

- **Per project, per minute**: A maximum of 600 queued jobs per project.
- **Per project, per day**: A maximum of 5,000 queued jobs per project.

## Cloud Storage MCP server

This section describes limits and quotas for Cloud Storage MCP server. For instructions on how to use it, see [Use the Cloud Storage MCP server](https://docs.cloud.google.com/storage/docs/use-cloud-storage-mcp).

| Limit | Value |
| --- | --- |
| Maximum file size | 8 MiB |
| Supported endpoints | Global only |

The following table describes rate limits per tool:

| Quota | Value |
| --- | --- |
| Requests for `McpListBuckets`, `McpListObjects`, `McpReadText`, `McpGetObjectMetadata`, `McpReadObject`, `McpGetBucketMetadata`, `McpGetBucketIamPolicy`, and `McpTestBucketIamPermissions` | 600 per minute per project per region |
| Requests for `McpCreateBucket`, `McpWriteText`, and `McpDeleteObject` | 300 per minute per project per region |
| Requests for `McpDeleteBucket` and `McpSetBucketIamPolicy` | 100 per minute per project per region |

## Bandwidth

| Quota | Value | Notes |
| --- | --- | --- |
| Maximum bandwidth for each [zone](https://docs.cloud.google.com/storage/docs/locations#location-z)<br>that has data egress from Cloud Storage to Google services per<br>project, per zone<br>Only available with [Rapid Bucket](https://docs.cloud.google.com/storage/docs/rapid/rapid-bucket). | 1 Tbps default quota per project, per zone, but might be lower or<br> higher based on your project's billing account history | You can [request\<br>quota increases by using the Google Cloud console](https://docs.cloud.google.com/storage/docs/bandwidth-usage#increase) on a<br>per-project, per-zone basis. Alternatively, you can request quota<br>increases by contacting your Technical Account Manager or Google<br>representative.<br>To learn how to view the Google egress limits for a project, see<br>[View and manage quotas](https://docs.cloud.google.com/docs/quotas/view-manage).<br>To learn how to view Google egress usage for a project, see<br>[Bandwidth\<br>monitoring](https://docs.cloud.google.com/storage/docs/bandwidth-usage#bandwidth-monitoring).<br>For more information about zonal buckets, see<br>[Rapid Bucket](https://docs.cloud.google.com/storage/docs/rapid/rapid-bucket). |
| Maximum bandwidth for each<br> [region](https://docs.cloud.google.com/storage/docs/locations#location-r)<br> that has data egress from Cloud Storage to Google services | 200 Gbps per region default quota for most projects, but might be<br> lower based on your project's billing account history | Egress to Cloud CDN and Media CDN is exempt from<br>this quota.<br>You can [request\<br>quota increases](https://docs.cloud.google.com/storage/docs/bandwidth-usage#increase) on a per-project basis.<br>To learn how to view the Google egress limits for a project, see<br>[View and manage quotas](https://docs.cloud.google.com/docs/quotas/view-manage).<br>To learn how to view Google egress usage for a project, see<br>[Bandwidth\<br>monitoring](https://docs.cloud.google.com/storage/docs/bandwidth-usage#bandwidth-monitoring). |
| Maximum bandwidth for each<br> [dual-region](https://docs.cloud.google.com/storage/docs/locations#location-dr)<br> that has data egress from Cloud Storage to Google services | 200 Gbps default quota for each region within a dual-region for most<br> projects, but might be lower based on your project's billing account<br> history | Egress to Cloud CDN and Media CDN is exempt from<br>this quota.<br>You can<br>[request a quota\<br>increase](https://docs.cloud.google.com/storage/docs/bandwidth-usage#increase) on a per-project basis.<br>To learn how to view the Google egress limits for a project, see<br>[View and manage quotas](https://docs.cloud.google.com/docs/quotas/view-manage).<br>To learn how to view Google egress usage for a project, see<br>[Bandwidth\<br>monitoring](https://docs.cloud.google.com/storage/docs/bandwidth-usage#bandwidth-monitoring). |
| Maximum bandwidth for each<br> [multi-region](https://docs.cloud.google.com/storage/docs/locations#location-mr)<br> that has data egress from Cloud Storage to Google services | 200 Gbps per region default quota for most projects, but might be<br> lower based on your project's billing account history | Egress to Cloud CDN and Media CDN is exempt from this<br>quota.<br>Each region within the given multi-region has a separate quota. For<br>example, say the project `my-project` has a multi-region<br>Google egress bandwidth quota of 200 Gbps for all regions within it. In<br>this scenario, the `us-east1` region has 200 Gbps of<br>bandwidth when supporting data egress to Google services from buckets<br>in the `us` multi-region, and the `us-west1`<br>region has 200 Gbps of bandwidth when supporting data egress to Google<br>services from buckets in the `us` multi-region.<br>To learn how to view the Google egress limits for a project, see<br>[View and manage quotas](https://docs.cloud.google.com/docs/quotas/view-manage).<br>To learn how to view Google egress usage for a project, see<br>[Bandwidth\<br>monitoring](https://docs.cloud.google.com/storage/docs/bandwidth-usage#bandwidth-monitoring).<br>You can [request a\<br>quota increase](https://docs.cloud.google.com/storage/docs/bandwidth-usage#increase) on a per-project basis. Note that generally you<br>should use buckets located in regions or dual-regions for workloads with<br>high egress rates to Google services. For existing buckets in<br>multi-regions that run large workloads in Google services, you can<br>[use Storage Transfer Service to\<br>move your data](https://docs.cloud.google.com/storage/docs/moving-buckets) to a bucket in a region or dual-region. |
| Maximum egress bandwidth for Internet requests accessing data from<br> buckets in a<br> [region](https://docs.cloud.google.com/storage/docs/locations#location-r) | 200 Gbps per region default quota for most projects, but might be<br> lower based on your project's billing account history | Egress to Cloud CDN and Media CDN due to<br>[cache\<br>misses](https://docs.cloud.google.com/cdn/docs/overview#cache_hits_and_cache_misses) is included in this quota.<br>To learn how to view the Internet egress limits for a project, see<br>[View and manage quotas](https://docs.cloud.google.com/docs/quotas/view-manage).<br>To learn how to view Internet egress usage for a project, see<br>[Bandwidth\<br>monitoring](https://docs.cloud.google.com/storage/docs/bandwidth-usage#bandwidth-monitoring).<br>You can [request\<br>quota increases](https://docs.cloud.google.com/storage/docs/bandwidth-usage#increase) on a per-project basis. |
| Maximum egress bandwidth for Internet requests accessing data from<br> buckets in a<br> [dual-region](https://docs.cloud.google.com/storage/docs/locations#location-dr) | 200 Gbps default quota for each region within a dual-region for most<br> projects, but might be lower based on your project's billing account<br> history | Egress to Cloud CDN and Media CDN due to<br>[cache\<br>misses](https://docs.cloud.google.com/cdn/docs/overview#cache_hits_and_cache_misses) is included in this quota.<br>To learn how to view the Internet egress limits for a project, see<br>[View and manage quotas](https://docs.cloud.google.com/docs/quotas/view-manage).<br>To learn how to view Internet egress usage for a project by region,<br>see<br>[Bandwidth\<br>monitoring](https://docs.cloud.google.com/storage/docs/bandwidth-usage#bandwidth-monitoring).<br>You can<br>[request a quota\<br>increase](https://docs.cloud.google.com/storage/docs/bandwidth-usage#increase) on a per-project basis. |
| Maximum egress bandwidth for Internet requests accessing data from<br> buckets in a given<br> [multi-region](https://docs.cloud.google.com/storage/docs/locations#location-mr) | 200 Gbps per region default quota for most projects, but might be<br> lower based on your project's billing account history | Egress to Cloud CDN and Media CDN due to<br>[cache\<br>misses](https://docs.cloud.google.com/cdn/docs/overview#cache_hits_and_cache_misses) is included in this quota.<br>Regions within the multi-region have separate multi-region Internet<br>egress quotas. For example, say `my-project` sends data from<br>a bucket located in the `us` multi-region to customers around<br>the world. In this scenario, different regions within the<br>`us` multi-region use their own Internet egress quota as data<br>is sent from the bucket to different parts of the world. Typically,<br>Internet egress quota is counted against the region that's<br>geographically closest to the data's destination.<br>To learn how to view the Internet egress limits for a project, see<br>[View and manage quotas](https://docs.cloud.google.com/docs/quotas/view-manage).<br>To learn how to view Internet egress usage for a project by region,<br>see<br>[Bandwidth\<br>monitoring](https://docs.cloud.google.com/storage/docs/bandwidth-usage#bandwidth-monitoring).<br>You can [request a\<br>quota increase](https://docs.cloud.google.com/storage/docs/bandwidth-usage#increase) on a per-project basis. |

When a project's bandwidth exceeds a certain quota, requests to affected
buckets can be throttled or can be rejected with a [retryable](https://docs.cloud.google.com/storage/docs/retry-strategy)`429 - rateLimitExceeded` error that includes details of the exceeded quota.
See [Bandwidth usage](https://docs.cloud.google.com/storage/docs/bandwidth-usage) for information about monitoring your bandwidth.

Was this helpful?