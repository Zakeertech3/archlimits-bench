- On this page
- [Quota and system limit errors](https://docs.cloud.google.com/bigquery/quotas#capabilities)
- [Slot quota usage calculation](https://docs.cloud.google.com/bigquery/quotas#slot_quota_usage_calculation)
- [Quota replenishment](https://docs.cloud.google.com/bigquery/quotas#quota_replenishment)
- [Request a quota increase](https://docs.cloud.google.com/bigquery/quotas#requesting_a_quota_increase)
- [Cap quota usage](https://docs.cloud.google.com/bigquery/quotas#cap_quota_usage)
- [Required permissions](https://docs.cloud.google.com/bigquery/quotas#required_permissions)
- [Troubleshoot](https://docs.cloud.google.com/bigquery/quotas#troubleshoot)
- [Get quota and system limit metric names](https://docs.cloud.google.com/bigquery/quotas#get-metric-names)
- [Jobs](https://docs.cloud.google.com/bigquery/quotas#jobs)
  - [Pending jobs](https://docs.cloud.google.com/bigquery/quotas#pending_jobs)
  - [Query jobs](https://docs.cloud.google.com/bigquery/quotas#query_jobs)
  - [Extract jobs](https://docs.cloud.google.com/bigquery/quotas#export_jobs)
  - [Load jobs](https://docs.cloud.google.com/bigquery/quotas#load_jobs)
  - [Copy jobs](https://docs.cloud.google.com/bigquery/quotas#copy_jobs)
- [Reservations](https://docs.cloud.google.com/bigquery/quotas#reservations)
- [Datasets](https://docs.cloud.google.com/bigquery/quotas#dataset_limits)
- [Tables](https://docs.cloud.google.com/bigquery/quotas#table_limits)
  - [All tables](https://docs.cloud.google.com/bigquery/quotas#all_tables)
  - [Standard tables](https://docs.cloud.google.com/bigquery/quotas#standard_tables)
  - [External tables](https://docs.cloud.google.com/bigquery/quotas#external_tables)
  - [Partitioned tables](https://docs.cloud.google.com/bigquery/quotas#partitioned_tables)
  - [Table clones](https://docs.cloud.google.com/bigquery/quotas#table_clones)
  - [Table snapshots](https://docs.cloud.google.com/bigquery/quotas#table_snapshots)
- [Views](https://docs.cloud.google.com/bigquery/quotas#view_limits)
  - [Logical views](https://docs.cloud.google.com/bigquery/quotas#standard_view_limits)
  - [Materialized views](https://docs.cloud.google.com/bigquery/quotas#materialized_view_limits)
- [Search indexes](https://docs.cloud.google.com/bigquery/quotas#index_limits)
- [AI indexes](https://docs.cloud.google.com/bigquery/quotas#ai_index_limits)
- [Vector indexes](https://docs.cloud.google.com/bigquery/quotas#vector_index_limits)
- [Routines](https://docs.cloud.google.com/bigquery/quotas#routines)
  - [User-defined functions](https://docs.cloud.google.com/bigquery/quotas#udf_limits)
  - [Remote functions](https://docs.cloud.google.com/bigquery/quotas#remote_function_limits)
  - [Table functions](https://docs.cloud.google.com/bigquery/quotas#table_function_limits)
  - [Stored procedures for Apache Spark](https://docs.cloud.google.com/bigquery/quotas#spark-procedure)
- [Notebooks](https://docs.cloud.google.com/bigquery/quotas#notebook_limits)
- [Saved queries](https://docs.cloud.google.com/bigquery/quotas#saved_query_limits)
- [Data manipulation language](https://docs.cloud.google.com/bigquery/quotas#data-manipulation-language-statements)
- [Multi-statement queries](https://docs.cloud.google.com/bigquery/quotas#multi_statement_query_limits)
- [Recursive CTEs in queries](https://docs.cloud.google.com/bigquery/quotas#recursive-ctes-limits)
- [Row-level security](https://docs.cloud.google.com/bigquery/quotas#row-level_security)
- [Data policies](https://docs.cloud.google.com/bigquery/quotas#data-policy-management)
- [BigQuery ML](https://docs.cloud.google.com/bigquery/quotas#bqml-quotas)
  - [Query jobs](https://docs.cloud.google.com/bigquery/quotas#query_jobs_2)
  - [CREATE MODEL statements](https://docs.cloud.google.com/bigquery/quotas#create_model_statements)
  - [Generative AI functions](https://docs.cloud.google.com/bigquery/quotas#generative_ai_functions)
  - [Cloud AI service functions](https://docs.cloud.google.com/bigquery/quotas#cloud_ai_service_functions)
  - [Function quota definitions](https://docs.cloud.google.com/bigquery/quotas#function_quota_definitions)
- [BigQuery Graph](https://docs.cloud.google.com/bigquery/quotas#graph-quotas)
- [BI Engine](https://docs.cloud.google.com/bigquery/quotas#biengine-limits)
- [BigQuery sharing (formerly Analytics Hub)](https://docs.cloud.google.com/bigquery/quotas#analytics-hub)
- [Knowledge Catalog automatic discovery](https://docs.cloud.google.com/bigquery/quotas#dataplex-discovery)
- [API quotas and limits](https://docs.cloud.google.com/bigquery/quotas#api_quotas_and_limits)
  - [BigQuery API](https://docs.cloud.google.com/bigquery/quotas#api_request_quotas)
  - [BigQuery Connection API](https://docs.cloud.google.com/bigquery/quotas#connection_api)
  - [BigQuery Migration API](https://docs.cloud.google.com/bigquery/quotas#migration-api-limits)
  - [BigQuery Reservation API](https://docs.cloud.google.com/bigquery/quotas#reservation-api-limits)
  - [BigQuery Data Policy API](https://docs.cloud.google.com/bigquery/quotas#data-policy-api-limits)
  - [IAM API](https://docs.cloud.google.com/bigquery/quotas#iam)
  - [Storage Read API](https://docs.cloud.google.com/bigquery/quotas#storage-limits)
  - [Storage Write API (gRPC)](https://docs.cloud.google.com/bigquery/quotas#write-api-limits)
- [Streaming inserts](https://docs.cloud.google.com/bigquery/quotas#streaming_inserts)
- [Bandwidth](https://docs.cloud.google.com/bigquery/quotas#bandwidth_limits)

# Quotas and limits    Stay organized with collections      Save and categorize content based on your preferences.

BigQuery uses quotas and system limits to help maintain fairness and
reduce spikes in resource use. Quotas and system limits restrict how much of a
resource your Google Cloud projects, folders, and organizations can use.

_Quotas_ have default values, but you can typically request
adjustments. _System limits_ are fixed values that can't be changed.

In most cases, if you try to use more of a resource than its quota or system
limit allows, the system blocks access, and your task fails.

For more information about quotas and system limits, see the
[Cloud Quotas overview](https://docs.cloud.google.com/docs/quotas/overview).

### Quota and system limit errors

Some error messages specify quotas or limits that you can increase, while other
error messages specify quotas or limits that you can't increase. Reaching a hard
limit means that you need to implement temporary or permanent workarounds or
best practices for your workload. Doing so is a best practice, even for quotas
or limits that can be increased. For details about both types of errors, see
[Troubleshoot quota and limit errors](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas).

### Slot quota usage calculation

For projects using the capacity-based pricing model, including
[BigQuery editions](https://docs.cloud.google.com/bigquery/docs/editions-intro), the **Used** column for the
**Total number of slots** quota reflects your total _allocated capacity_ in a
specific region. This value includes all of the baseline slots defined in your
reservations plus any active capacity commitments. Because baseline slots are
dedicated available resources, they appear as "used" by the quota system even
when idle. For more information on how this differs from resource monitoring, see
[Understand slot metrics](https://docs.cloud.google.com/bigquery/docs/reservations-monitoring#understand_slot_metrics).

By default, BigQuery
quotas and limits apply on a [per-project](https://docs.cloud.google.com/bigquery/docs/projects) basis.
Quotas and limits that apply on a different basis are indicated as
such; for example, the maximum number of columns _per table_, or the maximum
number of concurrent API requests _per user_.
Specific policies vary depending on resource availability, user profile,
Service Usage history, and other factors, and are subject to change without
notice.

### Quota replenishment

Daily quotas are replenished at regular intervals throughout the day,
reflecting their intent to guide rate limiting behaviors. Intermittent refresh is also done
to avoid long disruptions when quota is exhausted. More quota is typically
made available within minutes rather than globally replenished once daily.

### Request a quota increase

To adjust most quotas, use the Google Cloud console.
For more information, see
[Request a quota adjustment](https://docs.cloud.google.com/docs/quotas/help/request_increase).

For step-by-step guidance through the process of requesting a quota increase
in Google Cloud console, click **Guide me**:

[Guide me](https://console.cloud.google.com/bigquery?tutorial=bigquery_quota_request)

### Cap quota usage

To learn how you can limit usage of a particular resource by creating a quota
override, see
[Create quota override](https://docs.cloud.google.com/docs/quotas/view-manage#capping_usage).

### Required permissions

To view and update your BigQuery quotas in the
Google Cloud console, you need the same permissions as for any Google Cloud
quota. For more information, see
[Google Cloud quota permissions](https://docs.cloud.google.com/docs/quotas/permissions).

### Troubleshoot

For information about troubleshooting errors related to quotas and limits, see
[Troubleshooting BigQuery quota errors](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas).

## Get quota and system limit metric names

You can use the Google Cloud console or the Google Cloud CLI to find the metric
names and quota IDs (also called _limit names_) for your BigQuery
quotas and system limits:

[Console](https://docs.cloud.google.com/bigquery/quotas#console)[gcloud](https://docs.cloud.google.com/bigquery/quotas#gcloud)

1. In the Google Cloud console, go to the **Quotas & System Limits** page.

[Go to Quotas & System Limits](https://console.cloud.google.com/iam-admin/quotas)

2. Click filter\_list **Filter**, select **Service**, and then
select the BigQuery service that you want to inspect (for
example, **BigQuery API**, **BigQuery Reservation API**, or
**BigQuery Storage API**).

3. In the table header, click view\_column **Column display options**,
select **Metric** and **Limit name**, and then click **OK**.


Run the
[`gcloud beta quotas info list`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/quotas/info/list)
command:

```
gcloud beta quotas info list --project=PROJECT_ID_OR_NUMBER \
    --service=SERVICE_NAME \
    --format="table(metric, name, quota_id, dimensions)"
```

Replace the following:

- `PROJECT_ID_OR_NUMBER`: your Google Cloud project ID or project number.
- `SERVICE_NAME`: the name of the BigQuery service that you
want to inspect:
- Core BigQuery API: `bigquery.googleapis.com`
- Storage Read API and Storage Write API (gRPC):
`bigquerystorage.googleapis.com`
- BigQuery Reservation API: `bigqueryreservation.googleapis.com`
- BigQuery Migration API: `bigquerymigration.googleapis.com`
- BigQuery Data Transfer Service API: `bigquerydatatransfer.googleapis.com`
- BigQuery Connection API: `bigqueryconnection.googleapis.com`
- BigLake API: `biglake.googleapis.com`
- BigQuery sharing (formerly Analytics Hub) API:
`analyticshub.googleapis.com`
- BigQuery Data Policy API: `bigquerydatapolicy.googleapis.com`

## Jobs

Quotas and limits apply to jobs that BigQuery runs on your behalf
whether they are run by using Google Cloud console, the bq command-line tool, or
programmatically using the REST API or client libraries.

### Pending jobs

The following limit applies to pending jobs in BigQuery:

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of pending jobs | 50,000 jobs per project, per region | The concurrent number of jobs that can be in the pending state. This limit cannot be increased. For more information, see [Troubleshooting BigQuery quota errors.](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas) |

### Query jobs

The following quotas apply to query jobs created automatically by
running interactive queries, scheduled queries, and jobs submitted by using the
[`jobs.query`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/query)
and query-type [`jobs.insert`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/insert)
API methods.

For troubleshooting information, see the BigQuery
[Troubleshooting page](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas).

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [Query usage per day](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/query/usage) | **Metric:**`bigquery.googleapis.com/quota/query/usage`<br>**Quota ID:**`QueryUsagePerDay` | 200 Tebibytes (TiB) | This quota applies only to<br> [the on-demand query pricing model.](https://cloud.google.com/bigquery/pricing#on_demand_pricing)<br> Your project can run up to 200 TiB in queries per day. You can change this limit anytime. See [Create custom query quotas](https://docs.cloud.google.com/bigquery/docs/custom-quotas) to learn more about cost controls. |
| [Query usage per day per user](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/query/usage) | **Metric:**`bigquery.googleapis.com/quota/query/usage`<br>**Quota ID:**`QueryUsagePerUserPerDay` | Unlimited | This quota applies only to<br> [the on-demand query pricing model.](https://cloud.google.com/bigquery/pricing#on_demand_pricing)<br> There is no default limit on how many TiB in queries a user can run per day. You can set the limit anytime. Regardless of the per user limit, the total usage for all users in the project combined can never exceed the query usage per day limit. See [Create custom query quotas](https://docs.cloud.google.com/bigquery/docs/custom-quotas) to learn more about cost controls. |
| [GoogleSQL federated query cross-region bytes per day](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/query/cloud_sql_federated_query_cross_region_bytes) | **Metric:**`bigquery.googleapis.com/quota/query/cloud_sql_federated_query_cross_region_bytes`<br>**Quota ID:**`CloudSqlFederatedQueryCrossRegionBytesPerDay` | 1 TB | If the [BigQuery query processing location](https://docs.cloud.google.com/bigquery/docs/locations) and the<br> Cloud SQL instance location are different, then your query is a<br> cross-region<br> query. Your project can run up to 1 TB in cross-region queries<br> per day. See<br> [Cloud SQL\<br> federated queries](https://docs.cloud.google.com/bigquery/docs/cloud-sql-federated-queries). |
| [BigQuery Omni transferred bytes per day](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/query/cross_cloud_transfer_bytes) | **Metric:**`bigquery.googleapis.com/quota/query/cross_cloud_transfer_bytes`<br>**Quota ID:**`CrossCloudTransferBytesPerDay` | 1 TB | You can transfer up to 1 TB of data per day from [an Amazon S3\<br> bucket or from Azure Blob Storage](https://docs.cloud.google.com/bigquery/docs/omni-aws-cross-cloud-transfer). |
| [BigQuery Omni total query result size per day](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/query/omni_query_bytes) | **Metric:**`bigquery.googleapis.com/quota/query/omni_query_bytes`<br>**Quota ID:**`OmniQueriesBytesPerDay` | 1 TB | The total query result sizes for a project is 1 TB per day.<br> For more information, see<br> [BigQuery Omni\<br> limitations](https://docs.cloud.google.com/bigquery/docs/omni-introduction#limitations). |

The following system limits apply to query jobs created automatically by
running interactive queries, scheduled queries, and jobs submitted by using the
[`jobs.query`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/query)
and query-type [`jobs.insert`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/insert)
API methods:

| System limit | Value | Notes |
| --- | --- | --- |
| BigQuery Omni transferred bytes per job | 60 GB | The maximum transfer size per job is 60 GB when you run<br> `CREATE TABLE AS SELECT` (CTAS) or<br> `INSERT INTO SELECT` statements in<br> BigQuery Omni regions to<br> [filter data](https://docs.cloud.google.com/bigquery/docs/load-data-using-cross-cloud-transfer#filter-data)<br> during a cross-cloud transfer. This limit also applies to<br> [BigQuery Omni joins](https://docs.cloud.google.com/bigquery/docs/biglake-intro#cross-cloud_joins),<br> which runs an Omni CTAS query in the background to transfer data into<br> a temporary table in your BigQuery region. To request<br> an increase, [contact Support](https://docs.cloud.google.com/bigquery/docs/getting-support).<br> For more information, see<br> [BigQuery Omni join costs](https://docs.cloud.google.com/bigquery/docs/biglake-intro#cross-cloud_join_costs). |
| Bytes transferred by global queries per day per region pair | 180 TB | You can transfer up to 180 TB of data per day between each pair of<br> regions with [global queries](https://docs.cloud.google.com/bigquery/docs/global-queries).<br> To request a quota increase,<br> [contact Support](https://docs.cloud.google.com/bigquery/docs/getting-support). |
| Global queries copy jobs per project | 10,000 | You can execute up to 10,000 copy jobs per project when you run<br> [global queries](https://docs.cloud.google.com/bigquery/docs/global-queries) that copy<br> data between regions. One global query might trigger multiple copy jobs.<br> To request a quota increase,<br> [contact Support](https://docs.cloud.google.com/bigquery/docs/getting-support). |
| Bytes transferred by a single copy job in a global query | 100 GB | By default, a single copy job that is a part of a<br> [global query](https://docs.cloud.google.com/bigquery/docs/global-queries) can transfer a<br> maximum of 100 GB. To request a limit increase,<br> [contact Support](https://docs.cloud.google.com/bigquery/docs/getting-support). |
| Global project-level options updates | 5 | When you run a DDL statement that changes<br>[global configuration options](https://docs.cloud.google.com/bigquery/docs/default-configuration#global-settings),<br>you can run up to five statements every 10 seconds. This limit<br>applies to the following DDL statements:<br>- [`ALTER PROJECT SET OPTIONS`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language#alter_project_set_options_statement)<br>- [`ALTER ORGANIZATION SET OPTIONS`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language#alter_organization_set_options_statement) |
| Maximum number of queued interactive queries | 1,000 queries | Your project can queue up to 1,000 interactive queries.<br> Additional interactive queries that exceed this limit return a<br> quota error. To troubleshoot these errors, see [Avoid limits\<br> for high-volume interactive queries](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#interactive-query-queue-resolution). |
| Maximum number of queued batch queries | 20,000 queries | Your project can queue up to 20,000 batch queries. Additional batch<br> queries that exceed this limit return a quota error. |
| Maximum number of concurrent interactive queries against<br> Bigtable external data sources | 16 queries | Your project can run up to sixteen concurrent queries against a<br> [Bigtable external\<br> data source](https://docs.cloud.google.com/bigquery/external-data-bigtable). |
| Maximum number of concurrent queries that contain remote<br> functions | 10 queries | You can run up to ten concurrent queries with<br> [remote functions](https://docs.cloud.google.com/bigquery/docs/remote-functions) per project. |
| Maximum number of concurrent multi-statement queries | 1,000 multi-statement queries | Your project can run up to 1,000 concurrent<br> [multi-statement queries](https://docs.cloud.google.com/bigquery/docs/multi-statement-queries).<br> For other quotas and limits related to multi-statement queries, see [Multi-statement queries](https://docs.cloud.google.com/bigquery/quotas#multi_statement_query_limits). |
| Maximum number of concurrent legacy SQL queries that contain UDFs | 6 queries | Your project can run up to six concurrent legacy SQL queries with user-defined<br> functions (UDFs).<br> This limit includes both<br> [interactive](https://docs.cloud.google.com/bigquery/docs/running-queries#queries) and<br> [batch](https://docs.cloud.google.com/bigquery/docs/running-queries#batch) queries.<br> Interactive queries that contain UDFs also count toward the concurrent<br> limit for interactive queries. This limit does not apply to GoogleSQL<br> queries. |
| Daily query size limit | Unlimited | By default, there is no daily query size limit. However,<br> you can set limits on the amount of data users can query by<br> creating<br> [custom quotas](https://docs.cloud.google.com/bigquery/docs/custom-quotas)<br> to control [query\<br> usage per day](https://docs.cloud.google.com/bigquery/quotas#query_usage_per_day) or<br> [query usage\<br> per day per user](https://docs.cloud.google.com/bigquery/quotas#query_usage_per_day_per_user). |
| Daily destination table update limit | See [Maximum\<br> number of table operations per day](https://docs.cloud.google.com/bigquery/quotas#load_job_per_table.long). | Updates to destination tables in a query job count toward the limit on the<br> maximum number of table<br> operations per day for the destination tables. Destination table updates include<br> append and overwrite operations that are performed by queries that you run by<br> using the Google Cloud console, using the bq command-line tool, or calling the<br> [`jobs.query`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/query)<br> and query-type<br> [`jobs.insert`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/insert)<br> API methods. |
| Query/multi-statement query execution-time limit | 6 hours | A query or multi-statement query can execute for up to 6 hours, and<br>then it fails. However, BigQuery might internally retry a<br>query job due to transient issues, such as server restarts.<br>BigQuery can try a query up to three times, and each<br>attempt can run for up to 6 hours. As a result, it's possible for a<br>query to have a total runtime of more than 6 hours (up to 18 hours). To<br>check whether a job was retried, you can look for these signals:<br>- **Google Cloud console**: In the<br>   **Jobs explorer**,<br>   [compare\<br>   two jobs](https://docs.cloud.google.com/bigquery/docs/admin-jobs-explorer#compare-two-jobs). In the **Query level analysis** section,<br>   check the **Retry** field on the<br>   **Metrics** tab.<br>- **`INFORMATION_SCHEMA`**: In the<br>   [`INFORMATION_SCHEMA.JOBS`](https://docs.cloud.google.com/bigquery/docs/information-schema-jobs) views, check the<br>   `final_execution_duration_ms` column. If the difference<br>   between `start_time` and `end_time` is<br>   significantly larger than `final_execution_duration_ms`, then<br>   the query was retried.<br>- **BigQuery API**: In the<br>   [`JobStatistics`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/Job#JobStatistics) object, check the<br>   `finalExecutionDurationMs` field. If the difference between<br>   `startTime` and `endTime` is significantly larger<br>   than `finalExecutionDurationMs`, then the query was<br>   retried.<br>For more information, see<br>[Execution\<br>duration](https://docs.cloud.google.com/bigquery/docs/troubleshoot-queries#execution_duration) in the query troubleshooting documentation. The `CREATE MODEL` job timeout defaults to 24 hours, with the<br>exception of time series, AutoML, and hyperparameter tuning<br>jobs, which time out at 48 hours. |
| Maximum number of resources referenced per query | 1,000 resources | A query can reference up to 1,000 total of unique<br> [tables](https://docs.cloud.google.com/bigquery/docs/tables-intro), unique<br> [views](https://docs.cloud.google.com/bigquery/docs/views-intro), unique<br> [user-defined functions](https://docs.cloud.google.com/bigquery/docs/user-defined-functions)<br> (UDFs), and unique<br> [table\<br> functions](https://docs.cloud.google.com/bigquery/docs/table-functions)<br> after full expansion. This limit includes the following:<br> <br>- Tables, views, UDFs, and table functions directly<br>   referenced by<br>   the query.<br>- Tables, views, UDFs, and table functions referenced by other<br>   views/UDFs/table functions referenced in the query. |
| Maximum SQL query character length | 1,024k characters | A SQL query can be up to 1,024k characters long. This limit includes<br> comments and whitespace characters. If your query is longer, you receive<br> the following error: `The query is too large.` To stay within this<br> limit, consider replacing large arrays or lists with query parameters and breaking<br> a long query into multiple queries in the session. |
| Maximum unresolved legacy SQL query length | 256 KB | An unresolved legacy SQL query can be up to 256 KB long. If<br> your query is longer, you receive the following error: `The query<br>        is too large.`<br> To stay within this limit, consider replacing large arrays or lists with<br> query parameters. |
| Maximum unresolved GoogleSQL query length | 1 MB | An unresolved GoogleSQL query can be up to 1 MB long. If<br> your query is longer, you receive the following error: `The query is too<br>    large.`<br> To stay within this limit, consider replacing large arrays or lists with query<br> parameters. |
| Maximum resolved legacy and GoogleSQL query length | 12 MB | The limit on resolved query length includes the<br> length of all views and wildcard tables referenced by the query. |
| Maximum number of GoogleSQL query parameters | 10,000 parameters | A GoogleSQL query can have up to 10,000 parameters. |
| Maximum `secureContext` parameter size and count | 10,000 parameters, 1 MiB per value, 10 MiB total | When you use the<br> [`SECURE_CONTEXT`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/security_functions#secure_context)<br> function (Preview), `secureContext.secureParameterEntries` can<br> contain up to 10,000 key-value pairs and up to 10 MiB combined across all<br> values. Keys must be 1-127 characters long and match the regular expression<br> `^[a-zA-Z][a-zA-Z0-9]*$`, and each value must be a<br> `STRING` up to 1 MiB. |
| Maximum request size | 10 MB | The request size can be up to 10 MB, including additional properties such as<br> query parameters and `secureContext` parameters. |
| Maximum response size | 10 GB compressed | Sizes vary depending on compression<br> ratios for the data. The actual response size might be significantly larger<br> than 10 GB.<br> The maximum response size is unlimited when<br> [writing large query\<br> results to a destination table](https://docs.cloud.google.com/bigquery/docs/writing-results#large-results). |
| Maximum row size | 100 MB | The maximum row size is<br> approximate, because the limit is based on the internal representation of row data.<br> The maximum row size limit is enforced during certain stages of query job<br> execution. |
| Maximum columns in a table, query result, or view<br> definition | 10,000 columns | A table, query result, or view<br> definition can have up to 10,000 columns. This includes nested and repeated<br> columns. Deleted columns can continue to count towards the total number of columns. If you've deleted columns, then you might receive quota errors<br> until the total resets. |
| Maximum concurrent slots for on-demand pricing | 2,000 slots per project<br> 20,000 slots per organization | With on-demand pricing, your project can have up to 2,000 concurrent slots.<br> There is also a 20,000 concurrent slots cap at the organization level.<br> BigQuery tries to allocate slots fairly between projects<br> within an organization if their total demand is higher than 20,000 slots.<br> BigQuery slots are shared among all<br> queries in a single project. BigQuery might exceed this<br> limit to accelerate your queries. The capacity is subject to availability.<br> To check how many slots you're using, see<br> [Monitoring BigQuery using\<br> Cloud Monitoring](https://docs.cloud.google.com/bigquery/docs/monitoring). |
| Maximum CPU usage per scanned data for on-demand pricing | 256 CPU seconds per MiB scanned | With on-demand pricing, your query can use up to approximately 256 CPU seconds<br> per MiB of scanned data. If your query is too CPU-intensive for the amount of data<br> being processed, the query fails with a<br> `billingTierLimitExceeded` error.<br> For more information,<br> see [Error messages](https://docs.cloud.google.com/bigquery/docs/error-messages). |
| Multi-statement transaction table mutations | 100 tables | A [transaction](https://docs.cloud.google.com/bigquery/docs/transactions) can mutate data in at most 100 tables. |
| Multi-statement transaction partition modifications | 100,000 partition modifications | A [transaction](https://docs.cloud.google.com/bigquery/docs/transactions) can perform at most 100,000 partition modifications. |
| BigQuery Omni maximum query result size | 20 GiB uncompressed | The maximum result size is 20 GiB logical bytes when querying<br> [Microsoft Azure](https://docs.cloud.google.com/bigquery/docs/query-azure-data)<br> or [AWS](https://docs.cloud.google.com/bigquery/docs/query-aws-data)<br> data. If your query result is larger than 20 GiB, consider exporting<br> the results to [Amazon S3](https://docs.cloud.google.com/bigquery/docs/omni-aws-export-results-to-s3)<br> or [Blob Storage](https://docs.cloud.google.com/bigquery/docs/omni-azure-export-results-to-azure-storage).<br> For more information, see<br> [BigQuery Omni\<br> Limitations](https://docs.cloud.google.com/bigquery/docs/omni-introduction#limitations). |
| BigQuery Omni maximum row size | 10 MiB | The maximum row size is 10 MiB when querying<br> [Microsoft Azure](https://docs.cloud.google.com/bigquery/docs/query-azure-data)<br> or [AWS](https://docs.cloud.google.com/bigquery/docs/query-aws-data)<br> data. For more information, see<br> [BigQuery Omni\<br> Limitations](https://docs.cloud.google.com/bigquery/docs/omni-introduction#limitations). |
| Global queries transfer | 2 GiB/s | The bandwidth of transfer used by [global queries](https://docs.cloud.google.com/bigquery/docs/global-queries), per project, per region pair |

Although scheduled queries use features of the
[BigQuery Data Transfer Service](https://docs.cloud.google.com/bigquery/docs/dts-introduction),
scheduled queries are not transfers, and are not subject to
[load job limits](https://docs.cloud.google.com/bigquery/quotas#load_jobs).

### Extract jobs

The following quotas apply to jobs that
[extract data](https://docs.cloud.google.com/bigquery/docs/exporting-data)
from BigQuery by using the bq command-line tool, Google Cloud console,
or the extract-type [`jobs.insert`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/insert)
API method:

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [Maximum number of extracted bytes per day](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/extract/bytes) | **Metric:**`bigquery.googleapis.com/quota/extract/bytes`<br>**Quota ID:**`ExtractBytesPerDay` | 50 TiB | The 50 TiB per day limit (`ExtractBytesPerDay`) is an<br> abuse-prevention limit that applies only to extract jobs using the free<br> shared slot pool. You can extract up to 50 TiB of data per day from a<br> project at no cost using the shared slot pool. You can<br> [set up a Cloud Monitoring](https://docs.cloud.google.com/bigquery/docs/exporting-data#view_current_quota_usage)<br> alert policy that provides notification of the number of bytes<br> extracted. Extract jobs are exempt from the 50 TiB daily limit and can<br> exceed it if you do one of the following:<br> <br>- Create a [slot reservation](https://docs.cloud.google.com/bigquery/docs/reservations-intro#reservations)<br>   or use an existing reservation, and then<br>   [assign](https://docs.cloud.google.com/bigquery/docs/reservations-workload-management#assignments)<br>   your project to the reservation with job type `PIPELINE`.<br>   Because extract jobs use dedicated or autoscaled slot capacity<br>   instead of the shared pool, they bypass the 50 TiB daily quota. You<br>   are billed using<br>   [capacity-based pricing](https://cloud.google.com/bigquery/pricing#capacity_compute_analysis_pricing).<br>   `EXPORT DATA` statements aren't supported for<br>   `PIPELINE` reservations.<br>   <br>- Use the [`EXPORT DATA`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/export-statements#export_data_statement) SQL statement. Because the statement<br>   runs as a query job using query capacity rather than the shared<br>   extract pool, it is exempt from the extract bytes quota. You are<br>   billed using either<br>   [on-demand](https://cloud.google.com/bigquery/pricing#on_demand_pricing)<br>   or<br>   [capacity-based pricing](https://cloud.google.com/bigquery/pricing#capacity_compute_analysis_pricing),<br>   depending on how your project is configured.<br>   <br>- Use the [Storage Read API](https://docs.cloud.google.com/bigquery/docs/reference/storage).<br>   Because streaming reads read directly from BigQuery<br>   storage, they bypass extract job quotas. You are billed using the<br>   price for<br>   [streaming reads](https://cloud.google.com/bigquery/pricing#data_extraction_pricing).<br>   The expiration time is guaranteed to be at least<br>   [6 hours](https://docs.cloud.google.com/bigquery/docs/reference/storage#create_a_session)<br>   from session creation time. |
| [Maximum number of extract jobs per day](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/extract/count) | **Metric:**`bigquery.googleapis.com/quota/extract/count`<br>**Quota ID:**`ExtractJobsPerDay` | 100,000 extract jobs | The 100,000 extract jobs per day limit is an abuse-prevention limit<br> that applies only to extract jobs using the free shared slot pool. You<br> can run up to 100,000 extract jobs per day in a project at no cost<br> using the shared slot pool. Extract jobs are exempt from the 100,000<br> daily jobs limit and can exceed it if you do one of the following:<br> <br>- Create a [slot reservation](https://docs.cloud.google.com/bigquery/docs/reservations-intro#reservations)<br>   or use an existing reservation, and then<br>   [assign](https://docs.cloud.google.com/bigquery/docs/reservations-workload-management#assignments)<br>   your project to the reservation with job type `PIPELINE`.<br>   Because extract jobs use dedicated or autoscaled capacity instead of<br>   the shared pool, they completely bypass the daily extract job limit.<br>   You are billed using<br>   [capacity-based pricing](https://cloud.google.com/bigquery/pricing#capacity_compute_analysis_pricing).<br>   <br>- Use the [`EXPORT DATA`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/export-statements#export_data_statement) SQL statement. Because the statement<br>   runs as a query job, it is exempt from daily extract job limits. You<br>   are billed using either<br>   [on-demand](https://cloud.google.com/bigquery/pricing#on_demand_pricing)<br>   or<br>   [capacity-based pricing](https://cloud.google.com/bigquery/pricing#capacity_compute_analysis_pricing),<br>   depending on how your project is configured.<br>   <br>- Use the [Storage Read API](https://docs.cloud.google.com/bigquery/docs/reference/storage).<br>   Because streaming reads read directly from BigQuery<br>   storage, they bypass extract job quotas. You are billed using the<br>   price for<br>   [streaming reads](https://cloud.google.com/bigquery/pricing#data_extraction_pricing).<br>   The expiration time is guaranteed to be at least<br>   [6 hours](https://docs.cloud.google.com/bigquery/docs/reference/storage#create_a_session)<br>   from session creation time. |

The following system limits apply to extract jobs:

| System limit | Value | Notes |
| --- | --- | --- |
| Maximum table size extracted to a single file | 1 GB | You can extract up to 1 GB of table data to a single file. To extract more<br> than 1 GB of data, use a [wildcard](https://docs.cloud.google.com/bigquery/docs/exporting-data#exporting_data_into_one_or_more_files) to extract the data into multiple files. When you extract<br> data to multiple files, the size of the files varies. In some cases,<br> the size of the output files is more than 1 GB. |
| [Wildcard URIs](https://docs.cloud.google.com/bigquery/docs/exporting-data#exporting_data_into_one_or_more_files) per extract job | 500 URIs | An extract job can have up to 500 wildcard URIs. |

For more information about viewing your current extract job usage, see
[View current quota usage](https://docs.cloud.google.com/bigquery/docs/exporting-data#view_current_quota_usage).
For troubleshooting information, see
[Export troubleshooting](https://docs.cloud.google.com/bigquery/docs/exporting-data#troubleshooting).

### Load jobs

The following limits apply when you
[load data](https://docs.cloud.google.com/bigquery/loading-data-into-bigquery)
into BigQuery, using the
Google Cloud console, the bq command-line tool, or the load-type
[`jobs.insert`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/insert)
API method.

| System limit | Default | Notes |
| --- | --- | --- |
| Load jobs per table per day | 1,500 jobs | Load jobs, including failed load jobs, count toward the limit on the<br> number of table operations per day for the destination table.<br> For information about limits on the number of table operations per day<br> for standard tables and partitioned tables, see<br> [Tables](https://docs.cloud.google.com/bigquery/quotas#table_limits). |
| Load jobs per day | 100,000 jobs | Your project is replenished with a maximum of 100,000 load jobs quota every 24 hours.<br> Failed load jobs count toward this limit. In some cases, it is possible to run more<br> than 100,000 load jobs in 24 hours if a prior day's quota is<br> not fully used. |
| Maximum columns per table | 10,000 columns | A table can have up to 10,000 columns. This includes nested and repeated<br> columns. |
| Maximum size per load job | 15 TB | The total size for all of your CSV, JSON, Avro, Parquet, and ORC input<br> files can be up to 15 TB. This limit does not apply for jobs with a<br> reservation. |
| Maximum number of source URIs in job configuration | 10,000 URIs | A job configuration can have up to 10,000 source URIs. |
| Maximum number of files per load job | 10,000,000 files | A load job can have up to 10 million total files, including all files<br> matching all wildcard URIs. |
| Maximum number of files in the source Cloud Storage bucket | Approximately 60,000,000 files | A load job can read from a Cloud Storage bucket containing up to<br> approximately 60,000,000 files. |
| Load job execution-time limit | 6 hours | A load job fails if it executes for longer than six hours. |
| Avro: Maximum size for file data blocks | 16 MB | The size limit for Avro file data blocks is 16 MB. |
| CSV: Maximum cell size | 100 MB | CSV cells can be up to 100 MB in size. |
| CSV: Maximum row size | 100 MB | CSV rows can be up to 100 MB in size. |
| CSV: Maximum file size - compressed | 4 GB | The size limit for a compressed CSV file is 4 GB. |
| CSV: Maximum file size - uncompressed | 5 TB | The size limit for an uncompressed CSV file is 5 TB. |
| Newline-delimited JSON (ndJSON): Maximum row size | 100 MB | ndJSON rows can be up to 100 MB in size. |
| ndJSON: Maximum file size - compressed | 4 GB | The size limit for a compressed ndJSON file is 4 GB. |
| ndJSON: Maximum file size - uncompressed | 5 TB | The size limit for an uncompressed ndJSON file is 5 TB. |

If you regularly exceed the load job limits due to frequent updates, consider
[streaming data into BigQuery](https://docs.cloud.google.com/bigquery/docs/streaming-data-into-bigquery) instead.

For information on viewing your current load job usage, see [View current quota usage](https://docs.cloud.google.com/bigquery/docs/batch-loading-data#view_current_quota_usage).

#### BigQuery Data Transfer Service load job quota considerations

Load jobs created by BigQuery Data Transfer Service transfers are included in
BigQuery's quotas on load jobs. It's important to consider
how many transfers you enable in each project to prevent transfers and other
load jobs from producing `quotaExceeded` errors.

You can use the following equation to estimate how many load jobs are required
by your transfers:

`Number of daily jobs = Number of transfers x Number of tables x
Schedule frequency x Refresh window`

Where:

- `Number of transfers` is the number of transfer configurations you enable in
your project.
- `Number of tables` is the number of tables created by each specific transfer
type. The number of tables varies by transfer type:

  - Campaign Manager transfers create approximately 25 tables.
  - Google Ads transfers create approximately 60 tables.
  - Google Ad Manager transfers create approximately 40 tables.
  - Google Play transfers create approximately 25 tables.
  - Search Ads 360 transfers create approximately 50 tables.
  - YouTube transfers create approximately 50 tables.
- `Schedule frequency` describes how often the transfer runs. Transfer run schedules
are provided for each transfer type:

  - [Campaign Manager](https://docs.cloud.google.com/bigquery/docs/doubleclick-campaign-transfer#connector_overview)
  - [Google Ads](https://docs.cloud.google.com/bigquery/docs/adwords-transfer#connector_overview)
  - [Google Ad Manager](https://docs.cloud.google.com/bigquery/docs/doubleclick-publisher-transfer)
  - [Google Merchant Center](https://docs.cloud.google.com/bigquery/docs/merchant-center-transfer#supported_reports) (beta)
  - [Google Play](https://docs.cloud.google.com/bigquery/docs/play-transfer)
  - [Search Ads 360](https://docs.cloud.google.com/bigquery/docs/search-ads-transfer#connector_overview) (beta)
  - [YouTube Channel](https://docs.cloud.google.com/bigquery/docs/youtube-channel-transfer)
  - [YouTube Content Owner](https://docs.cloud.google.com/bigquery/docs/youtube-content-owner-transfer)
- `Refresh window` is the number of days to include in the data transfer. If you
enter 1, there is no daily backfill.


### Copy jobs

The following limits apply to BigQuery jobs for
[copying tables](https://docs.cloud.google.com/bigquery/docs/managing-tables#copy-table), including jobs
that create a copy, clone, or snapshot of a standard table, table clone, or
table snapshot.
The limits apply to jobs created by using the Google Cloud console, the
bq command-line tool, or the
[`jobs.insert` method](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/insert) that
specifies the [`copy` field](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/Job#JobConfiguration.FIELDS.copy)
in the job configuration.
Copy jobs count toward these limits whether they succeed or fail.

| System limit | Default | Notes |
| --- | --- | --- |
| Copy jobs per destination table per day |  | See [Table operations per day](https://docs.cloud.google.com/bigquery/quotas#load_job_per_table.long). |
| Copy jobs per day | 100,000 jobs | Your project can run up to 100,000 copy jobs per day. |
| Cross-region copy jobs per destination table per day | 100 jobs | Your project can run up to 100 cross-region copy jobs for a destination<br> table per day. |
| Cross-region copy jobs per day | 2,000 jobs | Your project can run up to 2,000 cross-region copy jobs per day. |
| Number of source tables to copy | 1,200 source tables | You can copy from up to 1,200 source tables per copy job. |

For information on viewing your current copy job usage, see [Copy jobs - View current quota usage](https://docs.cloud.google.com/bigquery/docs/managing-tables#view_current_quota_usage). For information
on troubleshooting copy jobs, see [Maximum number of copy jobs per day per project quota errors](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-maximum-number-of-copy-jobs-per-day-per-project-quota).

The following limits apply to
[copying\
datasets](https://docs.cloud.google.com/bigquery/docs/copying-datasets):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of tables in the source dataset | 25,000 tables | A source dataset can have up to 25,000 tables. |
| Maximum number of tables that can be copied per run to a destination<br> dataset in the same region | 20,000 tables | Your project can copy a maximum of 20,000 tables per run to a<br> destination dataset within the same region. If a source dataset contains<br> more than 20,000 tables, the BigQuery Data Transfer Service schedules sequential runs,<br> each copying up to 20,000 tables, until all tables are copied. These<br> runs are separated by a default interval of 24 hours, which users can<br> customize down to a minimum of 12 hours. |
| Maximum number of tables that can be copied per run to a destination<br> dataset in a different region | 1,000 tables | Your project can copy a maximum of 1,000 tables per run to a destination<br> dataset in a different region. If a source dataset contains more than<br> 1,000 tables, the BigQuery Data Transfer Service schedules sequential runs, each copying<br> up to 1,000 tables, until all tables are copied. These runs are<br> separated by a default interval of 24 hours, which users can customize<br> down to a minimum of 12 hours. |

## Reservations

The following quotas apply to
[reservations](https://docs.cloud.google.com/bigquery/docs/reservations-intro):

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [Total number of slots for the EU region](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/total_slots_eu) | **Metric:**`bigqueryreservation.googleapis.com/total_slots_eu`<br>**Quota ID:**`TotalSlotsPerProjectEU` | 5,000 slots | The maximum number of BigQuery slots you can purchase<br> in the EU multi-region by using the Google Cloud console. |
| [Total number of slots for the US region](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/total_slots_us) | **Metric:**`bigqueryreservation.googleapis.com/total_slots_us`<br>**Quota ID:**`TotalSlotsPerProjectUS` | 10,000 slots | The maximum number of BigQuery slots you can purchase<br> in the US multi-region by using the Google Cloud console. |
| [Total number of slots for the `us-east1` region](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/total_slots) | **Metric:**`bigqueryreservation.googleapis.com/total_slots`<br>**Quota ID:**`TotalSlotsPerProject` | 4,000 slots | The maximum number of BigQuery slots that you can<br> purchase in the listed region by using the Google Cloud console. |
| [Total number of slots for the following regions](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/total_slots):<br> `asia-south1`, `asia-southeast1`, `europe-west2`, `us-central1`, `us-west1` | **Metric:**`bigqueryreservation.googleapis.com/total_slots`<br>**Quota ID:**`TotalSlotsPerProject` | 2,000 slots | The maximum number of BigQuery slots that you can<br> purchase in each of the listed regions by using the Google Cloud console. |
| [Total number of slots for the following regions](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/total_slots):<br> `asia-east1`, `asia-northeast1`, `asia-northeast3`, `asia-southeast2`, `australia-southeast1`, `europe-north1`, `europe-west1`, `europe-west3`, `europe-west4`, `northamerica-northeast1`, `us-east4`, `southamerica-east1` | **Metric:**`bigqueryreservation.googleapis.com/total_slots`<br>**Quota ID:**`TotalSlotsPerProject` | 1,000 slots | The maximum number of BigQuery slots you can<br> purchase in each of the listed regions by using the Google Cloud console. |
| [Total number of slots for BigQuery Omni regions](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/total_slots_aws-us-east-1) | **Metric:**`bigqueryreservation.googleapis.com/totalslotsOMNI_REGION` (for example, `bigqueryreservation.googleapis.com/total_slots_aws-us-east-1`)<br>**Quota ID:**`TotalSlotsPerProjectOMNI_REGION` (for example, `TotalSlotsPerProjectAwsUSEast1`) | 100 slots | The maximum number of BigQuery slots you can purchase<br> in the [BigQuery Omni](https://docs.cloud.google.com/bigquery/docs/locations#omni-loc)<br> regions by using the Google Cloud console. |
| [Total number of slots for all other regions](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/total_slots) | **Metric:**`bigqueryreservation.googleapis.com/total_slots`<br>**Quota ID:**`TotalSlotsPerProject` | 500 slots | The maximum number of BigQuery slots you can<br> purchase in each other region by using the Google Cloud console. |
| [Number of administration projects for slot reservations](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/total_admin_projects) | **Metric:**`bigqueryreservation.googleapis.com/total_admin_projects`<br>**Quota ID:**`TotalAdminProjectsPerOrganization` | 10 projects per organization | The maximum number of [administration projects](https://docs.cloud.google.com/bigquery/docs/reservations-workload-management#admin-project) within an organization that can contain a<br> reservation or an active commitment for slots for a given location /<br> region. |

The following system limits apply to [reservations](https://docs.cloud.google.com/bigquery/docs/reservations-intro):

| System limit | Value | Notes |
| --- | --- | --- |
| Maximum number of [standard](https://docs.cloud.google.com/bigquery/docs/editions-intro) edition reservations | 10 reservations per project | The maximum number of standard edition reservations per administration project<br> within an organization for a given location / region. |
| Maximum number of [Enterprise or Enterprise Plus](https://docs.cloud.google.com/bigquery/docs/editions-intro) edition reservations | 200 reservations per project | The maximum number of Enterprise or Enterprise Plus edition reservations per administration project<br> within an organization for a given location / region. |
| Maximum number of [reservation groups](https://docs.cloud.google.com/bigquery/docs/reservations-workload-management#groups) | 10 reservation groups per project per location | By default, the maximum number of reservation groups per administration project<br> within an organization for a given location is 10. To request an increase,<br> [contact Cloud Customer Care](https://docs.cloud.google.com/bigquery/docs/getting-support). |
| Maximum number of slots in a reservation that is associated with a<br> reservation assignment with a `CONTINUOUS` job type. | 500 slots | When you want to create a reservation assignment that has a `CONTINUOUS`<br> job type, the associated reservation can't have more than 500 slots. |

## Datasets

The following limits apply to BigQuery
[datasets](https://docs.cloud.google.com/bigquery/docs/datasets):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of datasets | Unlimited | There is no limit on the number of datasets that a project can have. |
| Number of tables per dataset | Unlimited | When you use an API call, enumeration performance slows as you approach<br> 50,000 tables in a dataset. The Google Cloud console can display up to<br> 50,000 tables for each dataset. |
| Number of authorized resources<br> in a dataset's access control list | 2,500 resources | A dataset's access control list can have up to 2,500 total authorized<br>resources, including<br>[authorized views](https://docs.cloud.google.com/bigquery/docs/authorized-views),<br>[authorized datasets](https://docs.cloud.google.com/bigquery/docs/authorized-datasets),<br>and<br>[authorized functions](https://docs.cloud.google.com/bigquery/docs/authorized-functions).<br>If you exceed this limit due to a large number of authorized views, consider grouping the<br>views into authorized datasets.<br>As a best practice, group related views into authorized datasets when you design new<br>BigQuery architectures, especially multi-tenant architectures. |
| Number of dataset update operations per dataset per 10 seconds | 5 operations | Your project can make up to five dataset update operations every 10 seconds.<br> The dataset update limit includes all metadata update operations<br> performed by the following:<br> <br>- Google Cloud console<br>- The bq command-line tool<br>- BigQuery client libraries<br>- The following API methods:<br>  - [`datasets.insert`](https://docs.cloud.google.com/bigquery/docs/reference/v2/datasets/insert)<br>  - [`datasets.patch`](https://docs.cloud.google.com/bigquery/docs/reference/v2/datasets/patch)<br>  - [`datasets.update`](https://docs.cloud.google.com/bigquery/docs/reference/v2/datasets/update)<br>  - [`datasets.delete`](https://docs.cloud.google.com/bigquery/docs/reference/v2/datasets/delete)<br>  - [`datasets.undelete`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/datasets/undelete)<br>- The following DDL statements:<br>  - [`CREATE SCHEMA`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language#create_schema_statement)<br>  - [`ALTER SCHEMA`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language#alter_schema_set_options_statement)<br>  - [`DROP SCHEMA`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language#drop_schema_statement)<br>  - [`UNDROP SCHEMA`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language#undrop_schema_statement) |
| Maximum length of a dataset description | 16,384 characters | When you add a description to a dataset, the text can be at most 16,384<br> characters. |

## Tables

### All tables

The following limits apply to all BigQuery tables.

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum length of a column name | 300 characters | Your column name can be at most 300 characters. |
| Maximum length of a column description | 1,024 characters | When you add a description to a column, the text<br> can be at most 1,024 characters. |
| Maximum depth of nested records | 15 levels | Columns of type `RECORD` can contain nested<br> `RECORD` types, also called<br> _child_ records. The maximum nested depth limit is 15 levels.<br> This limit is independent of whether the records are scalar or<br> array-based (repeated). |
| Maximum length of a table description | 16,384 characters | When you add a description to a table, the text can be at most 16,384<br> characters. |

For troubleshooting information related to table quotas or limits, see the
[BigQuery Troubleshooting page](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas).

### Standard tables

The following limits apply to BigQuery standard (built-in)
[tables](https://docs.cloud.google.com/bigquery/docs/tables):

| System limit | Default | Notes |
| --- | --- | --- |
| Table modifications per day | 1,500 modifications | Your project can make up to 1,500 table modifications per table per day.<br>A [load job](https://docs.cloud.google.com/bigquery/quotas#load_jobs),<br>[copy job](https://docs.cloud.google.com/bigquery/quotas#copy_jobs), or<br>[query job](https://docs.cloud.google.com/bigquery/quotas#query_jobs)<br>that appends or overwrites table data counts as one modification to<br>the table. This limit cannot be changed.<br>This limit is enforced as a rate limit throughout the day, not as<br>a single quota allocated all at once. BigQuery<br>replenishes the available quota periodically. High-frequency bursts of<br>operations can exhaust the available quota, resulting in<br>`quotaExceeded` errors even if your total daily volume is<br>well below the daily limit of 1,500 modifications.<br>To optimize high-frequency ingestion, consider batching operations,<br>spacing out jobs evenly over time, or migrating to the<br>[BigQuery Storage Write API (gRPC)](https://docs.cloud.google.com/bigquery/docs/write-api).<br>DML statements are excluded and don't count toward the<br>number of table modifications per day.<br>Streaming data is excluded and doesn't count toward the<br>number of table modifications per day. |
| Maximum rate of table metadata update operations per table | 5 operations per 10 seconds | Your project can make up to five table metadata update operations per 10 seconds<br> per table. This limit applies to all table metadata update operations,<br> performed by the following:<br> <br>- Google Cloud console<br>- The bq command-line tool<br>- BigQuery client libraries<br>- The following API methods:<br>  - [`tables.insert`](https://docs.cloud.google.com/bigquery/docs/reference/v2/tables/insert)<br>  - [`tables.patch`](https://docs.cloud.google.com/bigquery/docs/reference/v2/tables/patch)<br>  - [`tables.update`](https://docs.cloud.google.com/bigquery/docs/reference/v2/tables/update)<br>- [DDL](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language) statements on tables<br>   <br> This limit also includes the combined total of all load jobs,<br> copy jobs, and query jobs that append to or overwrite a destination table<br> or that use a [DML](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/dml-syntax)`DELETE`, `INSERT`, `MERGE`,<br> `TRUNCATE TABLE`, or `UPDATE` statements to write<br> data to a table. Note that while DML statements count toward this limit, they are not subject to it if it is reached. DML operations have [dedicated rate limits](https://docs.cloud.google.com/bigquery/quotas#data-manipulation-language-statements).<br> <br>If you exceed this limit, you get an error message like<br>`Exceeded rate limits: too many table update operations for this<br>            table`.<br>This error is transient; you can retry with an exponential backoff.<br> <br>To identify the operations that count toward this limit, you can<br>[Inspect your logs](https://docs.cloud.google.com/bigquery/docs/reference/auditlogs#bigqueryauditmetadata_format). Refer to [Troubleshoot quota errors](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-maximum-update-table-metadata-limit) for guidance on diagnosing and resolving this error. |
| Maximum number of columns per table | 10,000 columns | Each table, query result,<br>or view definition can have up to 10,000 columns. This includes nested and<br>repeated columns. |

### External tables

The following limits apply to BigQuery tables with data stored on
Cloud Storage in Parquet, ORC, Avro, CSV, or JSON format:

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of source URIs per external table | 10,000 URIs | Each external table can have up to 10,000 source URIs. |
| Maximum number of files per external table | 10,000,000 files | An external table can have up to 10 million files, including all<br> files matching all wildcard URIs. |
| Maximum size of stored data on Cloud Storage per external table | 600 TB | An external table can have up to 600 terabytes across all<br> input files. This limit applies to the file sizes as stored on<br> Cloud Storage; this size is not the same as the size used in the<br> query [pricing](https://cloud.google.com/bigquery/pricing#on_demand_pricing) formula.<br> For [externally\<br> partitioned](https://docs.cloud.google.com/bigquery/docs/hive-partitioned-queries-gcs) tables, the limit is applied after<br> [partition pruning](https://docs.cloud.google.com/bigquery/docs/hive-partitioned-queries-gcs#partition_pruning). |
| Maximum number of files in the source Cloud Storage bucket | Approximately 300,000,000 files | An external table can reference a Cloud Storage bucket containing<br> up to approximately 300,000,000 files. For<br> [externally\<br> partitioned](https://docs.cloud.google.com/bigquery/docs/hive-partitioned-queries-gcs) tables, this limit is applied before<br> [partition pruning](https://docs.cloud.google.com/bigquery/docs/hive-partitioned-queries-gcs#partition_pruning). |

### Partitioned tables

The following limits apply to BigQuery
[partitioned tables](https://docs.cloud.google.com/bigquery/docs/partitioned-tables).

Daily partition modification limits apply to the combined total of all
[load jobs](https://docs.cloud.google.com/bigquery/quotas#load_jobs),
[copy jobs](https://docs.cloud.google.com/bigquery/quotas#copy_jobs), and
[query jobs](https://docs.cloud.google.com/bigquery/quotas#query_jobs)
that append to or overwrite a destination partition.

A single job can affect multiple partitions. For example, query jobs and load
jobs can write to multiple partitions. BigQuery uses the number
of partitions that a job modifies to determine how much of the daily partition
modification limit the job consumes. Streaming writes don't count toward daily
partition modification limits, but streamed tables remain subject to the
maximum limit of 10,000 partitions per partitioned table.

For strategies to stay within the limits for partitioned tables, see
[Maximum number of partitions per partitioned table limit errors](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-max-partitions-per-table) and
[Number of partition modifications for column-partitioned tables quota\
errors](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-number-column-partition-quota).

| System limit | Default | Notes |
| --- | --- | --- |
| Number of partitions per partitioned table | 10,000 partitions | Each partitioned table can have up to 10,000 partitions, excluding<br>the `__NULL__` and `__UNPARTITIONED__`<br>partitions. Because this limit applies per table rather than per<br>project, it doesn't appear on the **Quotas & System Limits**<br>page in the Google Cloud console. To monitor the number of partitions<br>per table, query the<br>[`INFORMATION_SCHEMA.PARTITIONS` view](https://docs.cloud.google.com/bigquery/docs/information-schema-partitions).<br>Load jobs, query jobs, multi-table copy jobs, and DML statements<br>enforce this limit synchronously and fail if they increase the table's<br>partition count above 10,000. When you stream data by using the<br>[Storage Write API (gRPC)](https://docs.cloud.google.com/bigquery/docs/write-api-grpc) or the<br>[Storage Write API (REST)](https://docs.cloud.google.com/bigquery/docs/write-api-rest), BigQuery buffers incoming<br>rows in the `__UNPARTITIONED__` partition and extracts<br>partitions asynchronously. To prevent data from becoming stuck in the<br>streaming buffer, background partition extraction doesn't reject writes<br>when a table reaches 10,000 partitions. However, a table with more than<br>10,000 partitions is in an unsupported state. Exceeding 10,000<br>partitions degrades background storage compaction and query<br>performance. In addition, subsequent load jobs, query jobs, multi-table<br>copy jobs, and DML statements that add partitions fail.<br>To stay within this limit, use<br>[clustering](https://docs.cloud.google.com/bigquery/docs/clustered-tables) with a coarser<br>partitioning granularity or set a<br>[partition expiration](https://docs.cloud.google.com/bigquery/docs/managing-partitioned-tables#partition-expiration). For troubleshooting steps, see<br>[Maximum number of partitions per partitioned table limit\<br>errors](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-max-partitions-per-table). |
| Number of partitions modified by a single job | 4,000 partitions | Each job operation (query or load) can affect up to 4,000 partitions.<br> BigQuery rejects any query or load job that attempts to<br> modify more than 4,000 partitions. |
| Number of partition modifications during ingestion-time per partitioned table<br> per day | 11,000 modifications | Your project can make up to 11,000 partition modifications per day.<br>A partition modification is when you append, update, delete, or<br>truncate data in a partitioned table. A partition<br>modification is counted for each type of data modification that you<br>make. For example, deleting one<br>row would count as one partition modification, just as deleting an<br>entire partition would also count as one modification. If you delete a<br>row from one partition and then insert it into another partition, this<br>would count as two partition modifications.<br>Modifications using DML statements or the streaming API don't count<br>toward the number of partition modifications per day. |
| Number of partition modifications per column-partitioned table per day | 30,000 modifications | Your project can make up to 30,000 partition modifications per day for<br>a column-partitioned table.<br>DML statements don't count toward the number of partition<br>modifications per day.<br>Streaming data doesn't count toward the number of partition<br>modifications per day. |
| Maximum rate of table metadata update operations per partitioned table | 50 modifications per 10 seconds | Your project can make up to 50 modifications per partitioned table every<br> 10 seconds. This limit applies to all partitioned table metadata update<br> operations, performed by the following:<br> <br>- Google Cloud console<br>- The bq command-line tool<br>- BigQuery client libraries<br>- The following API methods:<br>  - [`tables.insert`](https://docs.cloud.google.com/bigquery/docs/reference/v2/tables/insert)<br>  - [`tables.patch`](https://docs.cloud.google.com/bigquery/docs/reference/v2/tables/patch)<br>  - [`tables.update`](https://docs.cloud.google.com/bigquery/docs/reference/v2/tables/update)<br>- [DDL](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language) statements on tables<br>   <br> This limit also includes the combined total of all load jobs,<br> copy jobs, and query jobs that append to or overwrite a destination table<br> or that use a [DML](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/dml-syntax)`DELETE`, `INSERT`, `MERGE`,<br> `TRUNCATE TABLE`, or `UPDATE` statements to write<br> data to a table.<br> <br>If you exceed this limit, you get an error message like<br>`Exceeded rate limits: too many partitioned table update<br>          operations for this table`.<br>This error is transient; you can retry with an exponential backoff.<br> <br>To identify the operations that count toward this limit, you can<br>[Inspect your logs](https://docs.cloud.google.com/bigquery/docs/reference/auditlogs#bigqueryauditmetadata_format). |
| Number of possible ranges for range partitioning | 10,000 ranges | A range-partitioned table can have up to 10,000 possible ranges.<br> This limit applies to the partition specification when you create the<br> table. After you create the table, the limit also applies to the actual<br> number of partitions. |

### Table clones

The following limits apply to BigQuery
[table clones](https://docs.cloud.google.com/bigquery/docs/table-clones-intro):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of clones and snapshots in a chain | 3 table clones or snapshots | Clones and snapshots in combination<br> are limited to a depth of 3. When you clone or snapshot a base table, you can<br> clone or snapshot the result only two more times; attempting to clone or<br> snapshot the result a third time results in an error. For example, you can<br> create clone A of the base table, create snapshot B of clone A, and create<br> clone C of snapshot B. To make additional duplicates of the third-level clone<br> or snapshot, use a [copy operation](https://docs.cloud.google.com/bigquery/docs/managing-tables#copy-table) instead. |
| Maximum number of clones and snapshots for a base table | 1,000 table clones or snapshots | You can have no more than 1,000 existing clones and snapshots combined<br> of a given base table. For example, if you have 600 snapshots and 400 clones,<br> you reach the limit. |

### Table snapshots

The following limits apply to BigQuery
[table snapshots](https://docs.cloud.google.com/bigquery/docs/table-snapshots-intro):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of concurrent table snapshot jobs | 100 jobs | Your project can run up to 100 concurrent table snapshot jobs. |
| Maximum number of table snapshot jobs per day | 50,000 jobs | Your project can run up to 50,000 table snapshot jobs per day. |
| Maximum number of table snapshot jobs per table per day | 50 jobs | Your project can run up to 50 table snapshot jobs per table per day. |
| Maximum number of metadata updates per table snapshot per 10 seconds. | 5 updates | Your project can update a table snapshot's metadata up to five times every 10<br> seconds. |
| Maximum number of clones and snapshots in a chain | 3 table clones or snapshots | Clones and snapshots in combination<br> are limited to a depth of 3. When you clone or snapshot a base table, you can<br> clone or snapshot the result only two more times; attempting to clone or<br> snapshot the result a third time results in an error. For example, you can<br> create clone A of the base table, create snapshot B of clone A, and create<br> clone C of snapshot B. To make additional duplicates of the third-level clone<br> or snapshot, use a [copy operation](https://docs.cloud.google.com/bigquery/docs/managing-tables#copy-table) instead. |
| Maximum number of clones and snapshots for a base table | 1,000 table clones or snapshots | You can have no more than 1,000 existing clones and snapshots combined<br> of a given base table. For example, if you have 600 snapshots and 400 clones,<br> you reach the limit. |

## Views

The following quotas and limits apply to [views](https://docs.cloud.google.com/bigquery/docs/views-intro) and
[materialized views](https://docs.cloud.google.com/bigquery/docs/materialized-views-intro).

### Logical views

The following limits apply to BigQuery standard
[views](https://docs.cloud.google.com/bigquery/docs/views-intro):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of nested view levels | 16 levels | BigQuery supports up to 16 levels of nested views.<br> Creating views up to this limit is possible, but querying is limited to<br> 15 levels. If the limit is exceeded, BigQuery returns an<br> `INVALID_INPUT` error. |
| Maximum length of a GoogleSQL query used to define a view | 256 K characters | A single GoogleSQL query that defines a view can be up to 256 K<br> characters long. This limit applies to a single query and does not<br> include the length of the views referenced in the query. |
| Maximum number of authorized views per dataset |  | See [Datasets](https://docs.cloud.google.com/bigquery/quotas#auth_views_in_dataset_acl). |
| Maximum length of a view description | 16,384 characters | When you add a description to a view, the text can be at most 16,384<br> characters. |

### Materialized views

The following limits apply to BigQuery
[materialized views](https://docs.cloud.google.com/bigquery/docs/materialized-views-intro):

| System limit | Default | Notes |
| --- | --- | --- |
| Base table references (same project) | 100 materialized views | Each base table can be referenced by up to 100 materialized views<br> from the same project. |
| Base table references (entire organization) | 500 materialized views | Each base table can be referenced by up to 500 materialized views<br> from the entire organization. |
| Maximum number of authorized views per dataset |  | See [Datasets](https://docs.cloud.google.com/bigquery/quotas#auth_views_in_dataset_acl). |
| Maximum length of a materialized view description | 16,384 characters | When you add a description to a materialized view, the text can be at<br> most 16,384 characters. |
| Materialized view refresh job execution-time limit | 12 hours | A [materialized view\<br> refresh job](https://docs.cloud.google.com/bigquery/docs/materialized-views-monitor) can run for up to 12 hours before it fails. |

## Search indexes

The following limits apply to BigQuery
[search indexes](https://docs.cloud.google.com/bigquery/docs/search-intro):

| System limit | Default | Notes |
| --- | --- | --- |
| Number of `CREATE INDEX` or `ALTER INDEX`<br> DDL statements per project per region per day | 500 operations | Your project can issue up to 500 `CREATE INDEX` or<br> `ALTER INDEX` DDL operations every day within a region. |
| Number of search index DDL statements per table per day | 20 operations | Your project can issue up to 20 `CREATE INDEX`,<br> `ALTER INDEX`, or<br> `DROP INDEX` DDL operations per table per day. |
| Maximum total size of table data per organization allowed for search<br> index creation that does not run in a reservation | 100 TB in multi-regions; 20 TB in all other regions | You can create a search index for a table if the overall size of<br> tables with indexes in your organization is below your region's limit:<br> 100 TB for the `US` and `EU` multi-regions, and<br> 20 TB for all other regions. If your index-management jobs run in<br> [your\<br> own reservation](https://docs.cloud.google.com/bigquery/docs/search-index#use_your_own_reservation), then this limit doesn't apply. |
| Number of columns indexed with column granularity per table | 63 columns per table | A table can have up to 63 columns with `index_granularity` set to<br> `COLUMN`. Columns indexed with `COLUMN` granularity from setting the<br> `default_index_column_granularity` option count towards this limit.<br> There is no limit on the number of columns that are<br> indexed with `GLOBAL` granularity. For more information, see<br> [index with\<br> column granularity](https://docs.cloud.google.com/bigquery/docs/search-index#column-granularity). |

## AI indexes

The following limits apply to BigQuery
[AI indexes](https://docs.cloud.google.com/bigquery/docs/ai-index-overview):

| System limit | Default | Notes |
| --- | --- | --- |
| Base table maximum number of rows for on-demand projects | 1,000,000 rows | A table can have at most 1,000,000 rows to create an AI index in a<br> project without a `BACKGROUND` reservation. |
| Base table maximum number of rows for projects with a `BACKGROUND` reservation | 100,000,000 rows | A table can have at most 100,000,000 rows to create an AI index<br> in a project with a `BACKGROUND` reservation. |

## Vector indexes

The following limits apply to BigQuery
[vector indexes](https://docs.cloud.google.com/bigquery/docs/vector-search-intro):

| System limit | Default | Notes |
| --- | --- | --- |
| Base table minimum number of rows | 5,000 rows | A table must have at least 5,000 rows to create a vector index. |
| Base table maximum number of rows for index type `IVF` | 10,000,000,000 rows | A table can have at most 10,000,000,000 rows to create an<br> `IVF` vector index |
| Base table maximum number of rows for index type `TREE_AH` | 200,000,000 rows | A table can have at most 200,000,000 rows to create an<br> `TREE_AH` vector index |
| Base table maximum number of rows for partitioned index type<br> `TREE_AH` | 10,000,000,000 rows in total<br> 200,000,000 rows for each partition | A table can have at most 10,000,000,000 rows, and each partition can<br> have at most 200,000,000 rows to create a `TREE_AH`<br> partitioned vector index. |
| Maximum size of the array in the indexed column | 4,096 elements | The column to index can have at most 4,096 elements in the array. |
| Minimum table size for vector index population | 10 MB | If you create a vector index on a table that is under 10 MB,<br> then the index is not populated. Similarly, if you delete data from a<br> vector-indexed table such that the table size is under 10 MB, then<br> the vector index is temporarily disabled. This happens regardless of<br> whether you use your own reservation for your index-management jobs.<br> Once a vector-indexed table's size again exceeds 10 MB, its index is<br> populated automatically. |
| Number of `CREATE VECTOR INDEX` DDL statements per project<br> per region per day | 500 operations | For each project, you can issue up to 500<br> `CREATE VECTOR INDEX` operations per day for each region. |
| Number of vector index DDL statements per table per day | 10 operations | You can issue up to 10 `CREATE VECTOR INDEX` or<br> `DROP VECTOR INDEX` operations per table per day. |
| Maximum total size of table data per organization allowed for vector<br> index creation that does not run in a reservation | 6 TB | You can create a vector index for a table if the total size of tables<br> with indexes in your organization is under 6 TB. If your<br> index-management jobs run in<br> [your\<br> own reservation](https://docs.cloud.google.com/bigquery/docs/vector-index#use_your_own_reservation), then this limit doesn't apply. |

## Routines

The following quotas and limits apply to [routines](https://docs.cloud.google.com/bigquery/docs/routines).

### User-defined functions

The following limits apply to both temporary and persistent
[user-defined functions (UDFs)](https://docs.cloud.google.com/bigquery/docs/user-defined-functions) in GoogleSQL queries.

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum output per row | 5 MB | The maximum amount of data that your JavaScript UDF can output when<br> processing a single row is approximately 5 MB. |
| Maximum concurrent legacy SQL queries with Javascript UDFs | 6 queries | Your project can have up to six concurrent legacy SQL queries that contain UDFs<br> in JavaScript.<br> This limit includes both interactive and<br> [batch](https://docs.cloud.google.com/bigquery/docs/running-queries#batch) queries.<br> This limit does not apply to GoogleSQL queries. |
| Maximum JavaScript UDF resources per query | 50 resources | A query job can have up to 50 JavaScript UDF resources, such as inline<br> code blobs or external files. |
| Maximum size of inline code blob | 32 KB | An inline code blob in a UDF can be up to 32 KB in size. |
| Maximum size of each external code resource | 1 MB | The maximum size of each JavaScript code resource is one MB. |

The following limits apply to persistent UDFs:

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum length of a UDF name | 256 characters | A UDF name can be up to 256 characters long. |
| Maximum number of arguments | 256 arguments | A UDF can have up to 256 arguments. |
| Maximum length of an argument name | 128 characters | A UDF argument name can be up to 128 characters long. |
| Maximum depth of a UDF reference chain | 16 references | A UDF reference chain can be up to 16 references deep. |
| Maximum depth of a `STRUCT` type argument or output | 15 levels | A `STRUCT` type UDF argument or output can be up to<br> 15 levels deep. |
| Maximum number of fields in `STRUCT` type arguments or output<br> per UDF | 1,024 fields | A UDF can have up to 1024 fields in `STRUCT` type arguments<br> and output. |
| Maximum number of JavaScript libraries in a `CREATE FUNCTION`<br> statement | 50 libraries | A `CREATE FUNCTION` statement can have up to 50 JavaScript<br> libraries. |
| Maximum length of included JavaScript library paths | 5,000 characters | The path for a JavaScript library included in a UDF can be up to 5,000<br> characters long. |
| Maximum update rate per UDF per 10 seconds | 5 updates | Your project can update a UDF up to five times every 10 seconds. |
| Maximum number of authorized UDFs per dataset |  | See [Datasets](https://docs.cloud.google.com/bigquery/quotas#auth_views_in_dataset_acl). |
| Python UDFs: image storage bytes per project per region | 10 GiB | The total size in bytes of all container images used by Python UDFs in a<br> specific project and region. |
| Python UDFs: mutation limit | 30 per minute | You can create or update Python UDFs up to 30 times per minute per<br> region per project. For more information, see<br> [Maximum\<br> Python UDF mutations per minute](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-python-udf-mutation-limit). |
| Python UDFs: maximum concurrent builds | 50 builds | You can have up to 50 concurrent Python UDF builds in progress per<br> project per region. Additional builds wait and fail if they can't start<br> within the one-hour retry window. For more information, see<br> [Maximum\<br> concurrent Python UDF builds](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-max-concurrent-python-udf-builds). |
| Python UDFs: maximum number of concurrent python UDFs | 10 | You can run up to 10 concurrent queries that reference Python UDFs per<br> project. |

### Remote functions

The following limits apply to
[remote functions](https://docs.cloud.google.com/bigquery/docs/remote-functions) in
BigQuery.

For troubleshooting information, see [Maximum number of concurrent queries that\
contain remote functions](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-maximum-number-of-concurrent-remote-functions).

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of concurrent queries that contain remote<br> functions | 10 queries | You can run up to ten concurrent queries with<br> [remote functions](https://docs.cloud.google.com/bigquery/docs/remote-functions) per project. |
| Maximum input size | 5 MB | The maximum total size of all input arguments from a single row is 5<br> MB. |
| HTTP response size limit (Cloud Run functions 1st gen) | 10 MB | HTTP response body from your Cloud Run function 1st gen is up to<br> 10 MB. Exceeding this value causes query failures. |
| HTTP response size limit (Cloud Run functions 2nd gen or<br> Cloud Run) | 15 MB | HTTP response body from your Cloud Run function 2nd gen or<br> Cloud Run is up to 15 MB. Exceeding this value causes query<br> failures. |
| Max HTTP invocation time limit (Cloud Run functions 1st gen) | 9 minutes | You can set your own time limit for your Cloud Run function 1st<br> gen for an individual HTTP invocation, but the max time limit is<br> [9 minutes](https://docs.cloud.google.com/functions/quotas#time_limits).<br> Exceeding the time limit set for your Cloud Run function 1st gen can<br> cause HTTP invocation failures and query failure. |
| HTTP invocation time limit (Cloud Run functions 2nd gen or<br> Cloud Run) | 20 minutes | The time limit for an individual HTTP invocation to your<br> Cloud Run function 2nd gen or Cloud Run.<br> Exceeding this value can cause HTTP invocation failures and query failure. |
| Maximum number of HTTP invocation retry attempts | 20 | The maximum number of retry attempts for an individual HTTP invocation<br> to your Cloud Run function 1st gen, 2nd gen, or Cloud Run.<br> Exceeding this value can cause HTTP invocation failures and query failure. |

### Table functions

The following limits apply to BigQuery
[table functions](https://docs.cloud.google.com/bigquery/docs/table-functions):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum length of a table function name | 256 characters | The name of a table function can be up to 256 characters in length. |
| Maximum length of an argument name | 128 characters | The name of a table function argument can be up to 128 characters in<br> length. |
| Maximum number of arguments | 256 arguments | A table function can have up to 256 arguments. |
| Maximum depth of a table function reference chain | 16 references | A table function reference chain can be up to 16 references deep. |
| Maximum depth of argument or output of type `STRUCT` | 15 levels | A `STRUCT` argument for a table function can be up to 15<br> levels deep. Similarly, a `STRUCT` record in a table<br> function's output can be up to 15 levels deep. |
| Maximum number of fields in argument or return table of type<br> `STRUCT` per table function | 1,024 fields | A `STRUCT` argument for<br> a table function can have up to 1,024 fields.<br> Similarly, a `STRUCT`<br> record in a table function's output can have up to 1,024 fields. |
| Maximum number of columns in return table | 1,024 columns | A table returned by a table<br> function can have up to 1,024 columns. |
| Maximum length of return table column names | 128 characters | Column names in returned tables can be up to 128<br> characters long. |
| Maximum number of updates per table function per 10 seconds | 5 updates | Your project can update a table function up to five times every 10<br> seconds. |

### Stored procedures for Apache Spark

The following limits apply for [BigQuery stored procedures for\
Apache Spark](https://docs.cloud.google.com/bigquery/docs/spark-procedures):

| **System limit** | **Default** | **Notes** |
| --- | --- | --- |
| Maximum number of concurrent stored procedure queries | 50 | You can run up to 50 concurrent stored procedure queries for each<br> project. |
| Maximum number of in-use CPUs | 12,000 | You can use up to 12,000 CPUs for each project. Queries that have already<br> been processed don't consume this limit.<br>You can use up to 2,400 CPUs for each location for each project,<br>except in the following locations:<br>- `asia-south2`<br>- `australia-southeast2`<br>- `europe-central2`<br>- `europe-west8`<br>- `northamerica-northeast2`<br>- `southamerica-west1`<br>In these locations, you can use up to 500 CPUs for each location for<br>each project.<br>If you run concurrent queries in a multi-region location and a single region<br>location that is in the same geographic area, then your queries might consume<br>the same concurrent CPU quota. |
| Maximum total size of in-use standard persistent disks | 204.8 TB | You can use up to 204.8 TB standard persistent disks for each location<br>for each project. Queries that have already been processed don't consume<br>this limit.<br>If you run concurrent queries in a multi-region location and a single region<br>location that is in the same geographic area, then your queries might consume<br>the same standard persistent disk quota. |

## Notebooks

All [Dataform quotas and limits](https://docs.cloud.google.com/dataform/docs/quotas) and
[Colab Enterprise quotas and limits](https://docs.cloud.google.com/colab/docs/quotas) apply to
[notebooks in BigQuery](https://docs.cloud.google.com/bigquery/docs/programmatic-analysis).
The following limits also apply:

| **System limit** | **Default** | **Notes** |
| --- | --- | --- |
| Maximum notebook size | 20 MB | A notebook's size is the total of its content, metadata, and encoding overhead.<br>You can view the size of notebook content by expanding the notebook header, clicking<br>**View**, and then clicking **Notebook info**. |
| Maximum number of requests per second to Dataform | 100 | Notebooks are created and managed through Dataform.<br> Any action that creates or modifies a notebook counts against this quota.<br> This quota is shared with saved queries. For example, if you make 50 changes<br> to notebooks and 50 changes to saved queries within 1 second, you<br> reach the quota. |

## Saved queries

All [Dataform quotas and limits](https://docs.cloud.google.com/dataform/docs/quotas) apply to
[saved queries](https://docs.cloud.google.com/bigquery/docs/saved-queries-introduction).
The following
limits also apply:

| **System limit** | **Default** | **Notes** |
| --- | --- | --- |
| Maximum saved query size | 10 MB |  |
| Maximum number of requests per second to Dataform | 100 | Saved queries are created and managed through Dataform.<br> Any action that creates or modifies a saved query counts against this quota.<br> This quota is shared with notebooks. For example, if you make 50 changes<br> to notebooks and 50 changes to saved queries within 1 second, you<br> reach the quota. |

## Data manipulation language

The following limits apply for BigQuery
[data manipulation language (DML)](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-manipulation-language)
statements:

| System limit | Default | Notes |
| --- | --- | --- |
| DML statements per day | Unlimited | The number of DML statements your project can run per day is unlimited.<br> <br> DML statements _do not_ count toward the number of<br> [table modifications per day](https://docs.cloud.google.com/bigquery/quotas#load_job_per_table.long)<br> or the number of<br> [partitioned table\<br> modifications per day](https://docs.cloud.google.com/bigquery/quotas#load_job_per_partitioned_table.long) for partitioned tables.<br> DML statements have the following<br> [limitations](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-manipulation-language#dml-limitations)<br> to be aware of. |
| Concurrent `INSERT` DML statements per table per day | 1,500 statements | The first 1,500 `INSERT` statements<br> run immediately after they are submitted. After this limit is reached,<br> the concurrency of `INSERT` statements that write to a table<br> is limited to 10. Additional `INSERT` statements are added to<br> a `PENDING` queue. Up to 100 `INSERT` statements<br> can be queued against a table at any given time. When an<br> `INSERT` statement completes, the next `INSERT`<br> statement is removed from the queue and run.<br> <br> If you must run DML `INSERT` statements more frequently,<br> consider streaming data to your table using the<br> [Storage Write API (gRPC)](https://docs.cloud.google.com/bigquery/docs/write-api). |
| Concurrent mutating DML statements per table | 2 statements | BigQuery runs up to two concurrent mutating DML<br> statements (`UPDATE`, `DELETE`, and<br> `MERGE`) for each table. Additional mutating DML statements<br> for a table are queued. |
| Queued mutating DML statements per table | 20 statements | A table can have up to 20 mutating DML statements in the queue waiting to<br> run. If you submit additional mutating DML statements for<br> the table, then those statements fail. |
| Maximum time in queue for DML statement | 7 hours | An interactive priority DML statement can wait in the queue for up to<br> seven hours. If the statement has not run after seven hours, it fails. |
| Maximum rate of DML statements for each table | 25 statements every 10 seconds | Your project can run up to 25 DML statements every 10 seconds for each table. Both `INSERT` and mutating DML statements contribute to this limit. |

For more information about mutating DML statements, see
[`INSERT` DML concurrency](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-manipulation-language#insert_dml_concurrency) and
[`UPDATE, DELETE, MERGE` DML concurrency](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-manipulation-language#update_delete_merge_dml_concurrency).

## Multi-statement queries

The following limits apply to
[multi-statement queries](https://docs.cloud.google.com/bigquery/docs/multi-statement-queries) in
BigQuery.

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of concurrent multi-statement queries | 1,000 multi-statement queries | Your project can run up to 1,000 concurrent<br> [multi-statement queries](https://docs.cloud.google.com/bigquery/docs/multi-statement-queries). |
| Cumulative time limit | 24 hours | The cumulative time limit for a multi-statement query is 24 hours. |
| Statement time limit | 6 hours | The time limit for an individual statement within a<br> multi-statement query is 6 hours. |

## Recursive CTEs in queries

The following limits apply to
[recursive common table expressions (CTEs)](https://docs.cloud.google.com/bigquery/docs/recursive-ctes) in
BigQuery.

| System limit | Default | Notes |
| --- | --- | --- |
| Iteration limit | 500 iterations | The recursive CTE can execute this number of iterations. If this limit<br> is exceeded, an error is produced. To work around iteration limits, see<br> [Troubleshoot iteration limit errors](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/recursive-ctes#troubleshoot). |

## Row-level security

The following limits apply for BigQuery
[row-level access policies](https://docs.cloud.google.com/bigquery/docs/row-level-security-intro):

| **System limit** | **Default** | **Notes** |
| --- | --- | --- |
| Maximum number of row-access policies per table | 400 policies | A table can have up to 400 row-access policies. |
| Maximum number of row-access policies per query | 6000 policies | A query can access up to a total of 6000 row-access policies. |
| Maximum number of `CREATE` / `DROP` DDL statements<br> per policy per 10 seconds | 5 statements | Your project can make up to five `CREATE` or `DROP` statements<br> per row-access policy resource every 10 seconds. |
| `DROP ALL ROW ACCESS POLICIES` statements per table per<br> 10 seconds | 5 statements | Your project can make up to five `DROP ALL ROW ACCESS POLICIES`<br> statements per table every 10 seconds. |

## Data policies

The following limits apply for
[column-level access control](https://docs.cloud.google.com/bigquery/docs/column-level-security-intro) and
[column-level dynamic data masking](https://docs.cloud.google.com/bigquery/docs/column-data-masking-intro):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of data policies per policy tag | 8 policies per policy tag | Up to eight data policies per policy tag. One of these policies can be used for<br> [column-level access controls](https://docs.cloud.google.com/bigquery/docs/column-level-security#set_up_column-level_access_control).<br> Duplicate masking expressions are not supported. |
| Maximum number of taxonomies per project per region | 40 taxonomies per project per region | You can create up to 40 policy tag taxonomies per project in each region. |
| Maximum number of policy tags per taxonomy | 100 policy tags per taxonomy | A taxonomy can contain up to 100 policy tags. |
| Maximum depth of the policy tags tree | 5 levels | A policy tag hierarchy can be up to five levels deep from the root node<br> to the lowest-level subtag. The limit of 100 policy tags per taxonomy<br> still applies. |
| Length of a policy tag name | 200 bytes | A policy tag display name can be up to 200 bytes. |

## BigQuery ML

The following limits apply to BigQuery ML.

### Query jobs

All [query job quotas and limits](https://docs.cloud.google.com/bigquery/quotas#query_jobs) apply to GoogleSQL
query jobs that use BigQuery ML statements and functions.

### `CREATE MODEL` statements

The following limits apply to
[`CREATE MODEL`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create)
jobs:

| System limit | Default | Notes |
| --- | --- | --- |
| `CREATE MODEL`<br> statement queries per 48 hours for each project | 20,000 statement queries | Some models are trained by utilizing<br> [Vertex AI services](https://docs.cloud.google.com/vertex-ai/docs/start/introduction-unified-platform),<br> which have their own [resource and quota\<br> management](https://docs.cloud.google.com/vertex-ai/docs/quotas). |
| Execution-time limit | 24 hours or 48 hours | `CREATE MODEL`<br> job timeout defaults to 24 hours, with the exception of time series,<br> AutoML, and hyperparameter tuning jobs which timeout at 48<br> hours. |

### Generative AI functions

The following limits apply to functions that use Agent Platform large
language models (LLMs). For more information, see
[Function quota definitions](https://docs.cloud.google.com/bigquery/quotas#function_quota_definitions).

#### Requests per minute limits

The following limits apply to Agent Platform models that use a
requests per minute limit.

| Function | Model | Region | Requests per minute | Rows per job |
| --- | --- | --- | --- | --- |
| `AI.GENERATE_TEXT`<br>`ML.GENERATE_TEXT`<br>`AI.GENERATE_TABLE`<br>`AI.GENERATE`<br>`AI.GENERATE_BOOL`<br>`AI.GENERATE_DOUBLE`<br>`AI.GENERATE_INT` | [Supported Gemini 3 and later models](https://docs.cloud.google.com/bigquery/docs/generative-ai-overview#locations) | `US`, `EU`, and `global` multi-regional<br>endpoints<br>For more information, see<br>[Locations](https://docs.cloud.google.com/bigquery/docs/generative-ai-overview#locations) | No set quota. Quota determined by<br> [dynamic shared quota (DSQ)1](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota)<br> and<br> [Provisioned Throughput2](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/provisioned-throughput/overview) | N/A for Provisioned Throughput<br>7,600,000 to<br> 10,000,000 for DSQ, depending on the model, for a call with an average of<br> 500 input tokens and 50 output tokens |
| `AI.IF`<br>`AI.SCORE`<br>`AI.CLASSIFY` | [Supported Gemini 3 and later models](https://docs.cloud.google.com/bigquery/docs/generative-ai-overview#locations) | `US`, `EU`, and `global` multi-regional<br>endpoints<br>For more information, see<br>[Locations](https://docs.cloud.google.com/bigquery/docs/generative-ai-overview#locations) | No set quota. Quota determined by [dynamic shared quota (DSQ)1](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota) | 10,000,000 for a call with an average of 500 tokens in each input row<br> and 50 output tokens. |
| `AI.AGG` | Various Gemini models | See<br> [Locations](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-agg#locations) | No set quota. Quota determined by<br> [dynamic shared quota (DSQ)1](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota). | 20,000,000 |
| `AI.GENERATE_TEXT`<br>`ML.GENERATE_TEXT` | Anthropic Claude | See [Quotas by model and region](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/claude/use-claude#quotas) | See [Quotas by model and region](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/claude/use-claude#quotas) | The requests per minute value \* 60 \* 6 |
| Llama | See [Llama model region availability and quotas](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/llama/use-llama#regions-quotas) | See [Llama model region availability and quotas](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/llama/use-llama#regions-quotas) |
| Mistral AI | See [Mistral AI model region availability and quotas](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/mistral#regions-quotas) | See [Mistral AI model region availability and quotas](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/mistral#regions-quotas) |
| `AI.GENERATE_EMBEDDING5`<br>`AI.EMBED`<br>`AI.SIMILARITY`<br>`AI.SEARCH`<br>`VECTOR_SEARCH`<br>`ML.GENERATE_EMBEDDING5` | `text-embedding`<br>`text-multilingual-embedding` | [All regions that support remote models](https://docs.cloud.google.com/bigquery/docs/locations#locations-for-remote-models) | 1,5003,4 | 80,000,000 for a call with an average of 50 tokens in each input row<br> 14,000,000 for a call with an average of 600 tokens in each input row |
| `multimodalembedding` | [Supported European single regions](https://docs.cloud.google.com/bigquery/docs/locations#regions) | 1203 | 43,200 |
| Regions other than [supported European single regions](https://docs.cloud.google.com/bigquery/docs/locations#regions) | 6003 | 216,000 |
| `gemini-embedding-001` | [All regions that support remote models](https://docs.cloud.google.com/bigquery/docs/locations#locations-for-remote-models) | No set quota. Quota determined by<br> [dynamic shared quota (DSQ)1](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota). | 40,000,000 for DSQ, for a call with an average of 300 tokens in each<br> input row |
| `gemini-embedding-2` | `US`, `EU`, and `global` | No set quota. Quota determined by<br> [dynamic shared quota (DSQ)1](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota). | N/A |

1 When you use DSQ, there are no predefined quota limits on your
usage. Instead, DSQ provides access to a large shared pool of resources, which
are dynamically allocated based on real-time availability of resources and the
customer demand for the given model. When more customers are active, each
customer gets less throughput. Similarly, when fewer customers are active, each
customer might get higher throughput.

2 Provisioned Throughput is a fixed-cost, fixed-term
subscription available in several term-lengths.
Provisioned Throughput lets you reserve throughput for supported
generative AI models on Agent Platform.

3 To increase the quota, request a
[QPM quota adjustment](https://docs.cloud.google.com/docs/quotas/view-manage#requesting_higher_quota) in
Agent Platform. Allow 30 minutes for the increased quota value to
propagate.

4 You can increase the quota for Agent Platform `text-embedding` and `text-multilingual-embedding` models to 10,000 RPM without manual approval. This results in increased throughput of 500,000,000 rows per job or more, based on a call with an average of 50 tokens in each input row.

5 This function is limited to a maximum of 5 concurrently running
jobs per project.

For more information about quota for Agent Platform LLMs, see
[Generative AI on Agent Platform quota limits](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/quotas).

#### Tokens per day limits

The following daily limits apply to token usage for large language models
accessed through BigQuery generative AI functions. These limits
apply globally across all regions, and you can
[request an adjustment](https://docs.cloud.google.com/docs/quotas/view-manage#requesting_higher_quota) to
them. For
more information, see [Control costs with token quotas](https://docs.cloud.google.com/bigquery/docs/control-genai-costs).

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [AI input tokens per day](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/query/ai_input_tokens) | **Metric:**`bigquery.googleapis.com/quota/query/ai_input_tokens`<br>**Quota ID:**`GenAiInputTokensPerDay` | 200,000,000,000 | Input tokens (including cached tokens) used by the LLM. Applies per day, per project. |
| [AI input tokens per day per user](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/query/ai_input_tokens) | **Metric:**`bigquery.googleapis.com/quota/query/ai_input_tokens`<br>**Quota ID:**`GenAiInputTokensPerUserPerDay` | 150,000,000,000 | Input tokens (including cached tokens) used by the LLM. Applies per day, per project, per user. |
| [AI output tokens per day](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/query/ai_output_tokens) | **Metric:**`bigquery.googleapis.com/quota/query/ai_output_tokens`<br>**Quota ID:**`GenAiOutputTokensPerDay` | 20,000,000,000 | Output and thought tokens used by the LLM. Applies per day, per project. |
| [AI output tokens per day per user](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/query/ai_output_tokens) | **Metric:**`bigquery.googleapis.com/quota/query/ai_output_tokens`<br>**Quota ID:**`GenAiOutputTokensPerUserPerDay` | 15,000,000,000 | Output and thought tokens used by the LLM. Applies per day, per project, per user. |

### Cloud AI service functions

The following limits apply to functions that use Cloud AI services:

| **Function** | **Requests per minute** | **Rows per job** | **Number of concurrently running jobs** |
| --- | --- | --- | --- |
| [`ML.PROCESS_DOCUMENT`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-process-document) with documents averaging fifty pages | 600 | 100,000 (based on an average of 50 pages in each input document) | 5 |
| [`ML.TRANSCRIBE`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-transcribe) | 200 | 10,000 (based on an average length of 1 minute for each input audio file) | 5 |
| [`ML.ANNOTATE_IMAGE`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-annotate-image) | 1,800 | 648,000 | 5 |
| [`ML.TRANSLATE`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-translate) | 6,000 | 2,160,000 | 5 |
| [`ML.UNDERSTAND_TEXT`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-understand-text) | 600 | 21,600 | 5 |

For more information about quota for Cloud AI service APIs, see the following
documents:

- [Cloud Translation API quota and limits](https://docs.cloud.google.com/translate/quotas)
- [Vision API quota and limits](https://docs.cloud.google.com/vision/quotas)
- [Natural Language API quota and limits](https://docs.cloud.google.com/natural-language/quotas)
- [Document AI quota and limits](https://docs.cloud.google.com/document-ai/quotas)
- [Speech-to-Text quota and limits](https://docs.cloud.google.com/speech-to-text/quotas)

### Function quota definitions

The following list describes the quotas that apply to generative AI and Cloud
AI service functions:

- Functions that call an Agent Platform model use one
Agent Platform quota, which is queries per
minute (QPM). In this context, the queries are request calls from the function
to the Agent Platform model's API. The QPM quota applies to a base
model and all versions, identifiers, and tuned versions of that model. For
more information on the Agent Platform model quotas, see
[Generative AI on Agent Platform quota limits](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/quotas).
- Functions that call a Cloud AI service use the target service's request
quotas. Check the given Cloud AI service's quota reference for details.
- BigQuery ML uses the following quotas:

  - **Requests per minute**. This quota is the limit on the number of request
    calls per minute that functions can make to the Agent Platform
    model's or Cloud AI service's API. This limit applies to each project
    and is shared among all jobs using the same model endpoint.

    Calls to Agent Platform Gemini models have no
     predefined quota limits on your usage, because Gemini
     models use
     [dynamic shared quota (DSQ)](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota).
     DSQ provides access to a large shared pool of resources, which are
     dynamically allocated based on real-time availability of resources
     and the customer demand for the given model.

  - **Tokens per minute**. This quota is the limit on the number of tokens
     per minute that functions can send to the Agent Platform
     model's API. This limit applies to each project.

    For functions that call an
     Agent Platform foundation model, the
     number of tokens per minute varies depending on the
     Agent Platform model endpoint,
     version, and region, as well as criteria such as resource
     availability, user profile, and service usage history. This quota is
     conceptually the same as the QPM quota used by
     Agent Platform.

  - **Rows per job**. The `Rows per job` value serves as a performance
    benchmark, approximating the processing capacity when a single job has
    exclusive use of the project's model endpoint resources. The actual
    number of processed rows depends on many factors, including the size of
    the input request to the model, the size of output responses from the
    model, and availability of dynamic shared quota. The following examples
    show some common scenarios:

    - For Gemini endpoints, the number of rows processable by
      the `AI.GENERATE_TEXT` or `ML.GENERATE_TEXT` function depends on input and
      output token counts. For example, the `gemini-3.5-flash` endpoint can
      process several million rows per job when calls average 2,000 input tokens
      and a maximum of 50 output tokens, decreasing to roughly 1 million rows
      when calls average 10,000 input tokens and a maximum of 3,000 output
      tokens.

    - The `ML.PROCESS_DOCUMENT` function can process more rows per job for
      short documents as opposed to long documents.

    - The `ML.TRANSCRIBE` function can process more rows per job for
      short audio clips as opposed to long audio clips.
  - **Number of concurrently running jobs**. This quota is the
    limit per project on the number of SQL queries that can run at the same
    time for the given function.

The following examples show how to interpret quota limitations in typical
situations:

- I have a quota of 1,000 QPM in Agent Platform, so a query with
100,000 rows should take around 100 minutes. Why is the job running longer?

Job runtimes can vary even for the same input data. In
Agent Platform, remote procedure calls (RPCs) have different
priorities in order to avoid quota drainage. When there isn't enough quota,
RPCs with lower priorities wait and possibly fail if it takes too long to
process them.

- How should I interpret the rows per job quota?

In BigQuery, a query can execute for up to six hours. The
maximum supported rows is a function of this timeline and your
Agent Platform QPM quota, in order to make sure that
BigQuery can complete query processing in six hours. Since
typically a query can't use the whole quota, this is a lower
number than your QPM quota multiplied by 360.

- What happens if I run a batch inference job on a table with more
rows than the rows per job quota, for example 10,000,000 rows?

BigQuery only processes the number of rows specified by the
rows per job quota. You are only charged for the successful API calls for
that number of rows, instead of the full 10,000,000 rows in your table. For
the rest of the rows, BigQuery responds to the request with a
`A retryable error occurred: the maximum size quota per query has reached`
error, which is returned in the `status` column of the result. You can use
this set of [SQL scripts](https://github.com/GoogleCloudPlatform/bigquery-ml-utils/tree/master/sql_scripts/remote_inference) or this [Dataform package](https://github.com/dataform-co/dataform-bqml)
to iterate through inference calls until all rows
are successfully processed.

- I have many more rows to process than the rows per job quota. Will
splitting my rows across multiple queries and running them simultaneously
help?

No, because these queries are consuming the same BigQuery ML
requests per minute quota and Agent Platform QPM quota. If there
are multiple queries that all stay within the rows per job quota and number
of concurrently running jobs quota, the cumulative processing exhausts the
requests per minute quota.


## BigQuery Graph

The following limits apply to [BigQuery Graph](https://docs.cloud.google.com/bigquery/docs/graph-overview):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of tables referenced by a graph | 1,000 tables | A graph can reference up to 1,000 total node and edge tables in its<br> node and edge definitions. |
| Maximum number of key columns per node or edge table | 16 columns | You can define a key that uses up to 16 columns on a node or edge<br> table of a graph. |
| Maximum number of columns per node reference | 16 columns | A source key or destination key can reference up to 16 columns<br> from a node table in a graph. |
| Maximum number of columns per edge reference | 16 columns | An edge's source key or destination key can reference up to 16 columns<br> from the edge table. |
| Maximum number of labels on a graph | 1,000 labels | You can define up to 1,000 total node and edge labels on a graph. |
| Maximum number of labels defined per node or edge | 20 labels | You can define up to 20 labels on a node or edge in a graph. |
| Maximum number of properties defined on a graph | 5,000 properties | You can define up to 5,000 properties on a graph. |
| Maximum number of properties defined per label | 1,000 properties | You can define up to 1,000 properties per label on a graph. |

## BI Engine

The following limits apply to [BigQuery BI Engine](https://docs.cloud.google.com/bigquery/docs/bi-engine-intro).

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum reservation size per project per location ( [BigQuery BI Engine](https://docs.cloud.google.com/bigquery/docs/bi-engine-intro)) | 250 GiB | 250 Gib is the default maximum reservation size per project per location.<br> You can [request an increase](https://docs.google.com/forms/d/1KX2E2ggOy1eUNB0Hjf9l9l0Sm0TbmPuS0XvyZtdnRes/viewform) of the maximum reservation capacity for your projects.<br> Reservation increases are available in most regions, and might take 3 or more business days<br> depending on the size of the increase requested. Please contact your Google Cloud<br> representative or Cloud Customer Care for urgent requests. |
| Maximum number of rows per query | 7 billion | Maximum number of rows per query. |

## BigQuery sharing (formerly Analytics Hub)

The following limits apply to [BigQuery sharing (formerly Analytics Hub)](https://docs.cloud.google.com/bigquery/docs/analytics-hub-introduction):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of data exchanges per project | 500 exchanges | You can create up to 500 data exchanges in a project. |
| Maximum number of listings per data exchange | 1,000 listings | You can create up to 1,000 listings in a data exchange. |
| Maximum number of linked datasets per shared dataset | 1,000 linked datasets | All BigQuery sharing subscribers, combined, can have a maximum<br> of 1,000 linked datasets per shared dataset. |

## Knowledge Catalog automatic discovery

The following limits apply to [Knowledge Catalog automatic discovery](https://docs.cloud.google.com/knowledge-catalog/docs/cloud-storage-discovery):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum BigQuery, BigLake, or external<br> tables per Cloud Storage bucket that a discovery scan supports | 1000 BigQuery tables per bucket | You can create up to 1,000 BigQuery tables per<br> Cloud Storage bucket. |

## API quotas and limits

These quotas and limits apply to [BigQuery API](https://docs.cloud.google.com/bigquery/docs/reference/libraries-overview) requests.

### BigQuery API

The following quotas apply to
[BigQuery API](https://docs.cloud.google.com/bigquery/docs/reference/rest) (core)
requests:

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [Requests per day](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/unlimited_requests) | **Metric:**`bigquery.googleapis.com/unlimited_requests`<br>**Quota ID:**`UnlimitedRequestsPerDayPerProject` | Unlimited | Your project can make an unlimited number of BigQuery API requests per<br> day. |
| [Maximum `tabledata.list` bytes per minute](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/tabledata/list_bytes_us) | **Metrics:**`bigquery.googleapis.com/quota/tabledata/list_bytes_us`, `bigquery.googleapis.com/quota/tabledata/list_bytes_eu`, `bigquery.googleapis.com/quota/tabledata/list_bytes_regional`<br>**Quota IDs:**`ListBytesPerSecondUs`, `ListBytesPerSecondEu`, `ListBytesPerSecondRegional` | 7.5 GB in multi-regions; 3.7 GB in all other regions | Your project can return a maximum of 7.5 GB of table row data per<br> minute using [`tabledata.list`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tabledata/list) in the `us` and<br> `eu` multi-regions, and 3.7 GB of table row data per minute<br> in all other regions. This quota applies to the project that contains<br> the table being read. Other APIs including<br> [`jobs.getQueryResults`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/getQueryResults) and<br> fetching results from [`jobs.query`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/query) and [`jobs.insert`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/insert) can also consume this quota.<br> For troubleshooting information, see the [Troubleshooting page](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-maximum-tabledata-list-bytes-per-second-per-project-quota).<br> <br>The [BigQuery Storage Read API](https://docs.cloud.google.com/bigquery/docs/reference/storage) can sustain significantly higher throughput than<br>`tabledata.list`. If you need more throughput than allowed<br>under this quota, consider using the BigQuery Storage Read API. |

The following system limits apply to [BigQuery API](https://docs.cloud.google.com/bigquery/docs/reference/rest)
(core) requests:

| System limit | Value | Notes |
| --- | --- | --- |
| Maximum number of API requests per second per user per method | 100 requests | A user can make up to 100 API requests per second to an API method.<br> If a user makes more than 100 requests per second to a method,<br> then throttling can occur.<br> This limit does not apply to<br> [streaming inserts](https://docs.cloud.google.com/bigquery/streaming-data-into-bigquery).<br> <br> For troubleshooting information, see the [Troubleshooting page](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-maximum-api-request-limit). |
| Maximum number of concurrent API requests per user | 300 requests | If a user makes more than 300 concurrent requests, throttling can occur.<br> This limit does not apply to streaming inserts. |
| Maximum request header size | 16 KiB | Your BigQuery API request can be up to 16 KiB, including the request<br> URL and all headers. This limit does not apply to the request body, such<br> as in a `POST` request. |
| Maximum [`jobs.get`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/get) requests per second | 1,000 requests | Your project can make up to 1,000<br> `jobs.get`<br> requests per second. |
| Maximum [`jobs.query`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/query) response size | 20 MB | By default, there is no maximum row count for the number of rows of<br> data returned by `jobs.query` per page of results. However,<br> you are limited to the 20-MB maximum response size. You can alter the<br> number of rows to return by using the `maxResults`<br> parameter. |
| Maximum [`jobs.getQueryResults`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/getQueryResults) row size | 20 MB | The maximum row size is approximate because the limit is based on the<br> internal representation of row data. The limit is enforced during<br> transcoding. |
| Maximum [`projects.list`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/projects/list) requests per second | 10 requests | A user can make up to 10<br> `projects.list` requests per second. |
| Maximum number of<br> [`tabledata.list`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tabledata/list) requests per second | 1,000 requests | Your project can make up to 1,000 `tabledata.list`<br> requests per second. |
| Maximum rows per [`tabledata.list`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tabledata/list) response | 100,000 rows | A `tabledata.list` call can return up to 100,000 table rows.<br> For more information, see<br> [Reference: API limits\<br> and criteria](https://docs.cloud.google.com/bigquery/docs/paging-results#api-limits). |
| Maximum [`tabledata.list`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tabledata/list) row size | 100 MB | The maximum row size is approximate because the limit is based on the<br> internal representation of row data. The limit is enforced during<br> transcoding. |
| Maximum [`tables.insert`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tables/insert) requests per second | 10 requests | A user can make up to 10 `tables.insert` requests per second.<br> The `tables.insert` method creates a new,<br> empty table in a dataset. |

### BigQuery Connection API

The following quotas apply to
[BigQuery Connection API](https://docs.cloud.google.com/bigquery/docs/working-with-connections)
requests:

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [Read requests per minute](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryconnection.googleapis.com&metric=bigqueryconnection.googleapis.com/read_requests) | **Metric:**`bigqueryconnection.googleapis.com/read_requests`<br>**Quota ID:**`ReadRequestsPerMinutePerProject` | 1,000 requests per minute | Your project can make up to 1,000 requests per minute to<br> BigQuery Connection API methods that read connection data. |
| [Write requests per minute](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryconnection.googleapis.com&metric=bigqueryconnection.googleapis.com/write_requests) | **Metric:**`bigqueryconnection.googleapis.com/write_requests`<br>**Quota ID:**`WriteRequestsPerMinutePerProject` | 100 requests per minute | Your project can make up to 100 requests per minute to BigQuery Connection API<br> methods that create or update connections. |
| [BigQuery Omni connections created per minute](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryconnection.googleapis.com&metric=bigqueryconnection.googleapis.com/bq_omni_connection_creations) | **Metric:**`bigqueryconnection.googleapis.com/bq_omni_connection_creations`<br>**Quota ID:**`BQOmniConnectionsCreatedPerMinute` | 10 connections created per minute | Your project can create up to 10 BigQuery Omni connections<br> total across both AWS and Azure per minute. |
| [BigQuery Omni connection uses](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryconnection.googleapis.com&metric=bigqueryconnection.googleapis.com/bq_omni_connection_uses) | **Metric:**`bigqueryconnection.googleapis.com/bq_omni_connection_uses`<br>**Quota ID:**`BQOmniConnectionUsesPerMinute` | 500 connection uses per minute | Your project can use a BigQuery Omni connection up to 500 times<br> per minute. This applies to operations which use your connection to<br> access your AWS account, such as querying a table. |

### BigQuery Migration API

The following quotas apply to the
[BigQuery Migration API](https://docs.cloud.google.com/bigquery/docs/reference/migration/rpc). The following
default values apply in most cases. The defaults for your project might be
different:

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [EDWMigration Service List Requests per minute](https://console.cloud.google.com/iam-admin/quotas?service=bigquerymigration.googleapis.com&metric=bigquerymigration.googleapis.com/edwmigration_service_list_requests) | **Metric:**`bigquerymigration.googleapis.com/edwmigration_service_list_requests`<br>**Quota ID:**`ListRequestsPerMinutePerProject` | 12,000 requests | Your project can make up to 12,000 Migration API List requests per<br> minute. |
| [EDWMigration Service List Requests per minute per user](https://console.cloud.google.com/iam-admin/quotas?service=bigquerymigration.googleapis.com&metric=bigquerymigration.googleapis.com/edwmigration_service_list_requests) | **Metric:**`bigquerymigration.googleapis.com/edwmigration_service_list_requests`<br>**Quota ID:**`ListRequestsPerMinutePerProjectPerUser` | 2,500 requests | Each user can make up to 2,500 Migration API List requests per minute. |
| [EDWMigration Service Get Requests per minute](https://console.cloud.google.com/iam-admin/quotas?service=bigquerymigration.googleapis.com&metric=bigquerymigration.googleapis.com/edwmigration_service_get_requests) | **Metric:**`bigquerymigration.googleapis.com/edwmigration_service_get_requests`<br>**Quota ID:**`GetRequestsPerMinutePerProject` | 25,000 requests | Your project can make up to 25,000 Migration API Get requests per<br> minute. |
| [EDWMigration Service Get Requests per minute per user](https://console.cloud.google.com/iam-admin/quotas?service=bigquerymigration.googleapis.com&metric=bigquerymigration.googleapis.com/edwmigration_service_get_requests) | **Metric:**`bigquerymigration.googleapis.com/edwmigration_service_get_requests`<br>**Quota ID:**`GetRequestsPerMinutePerProjectPerUser` | 2,500 requests | Each user can make up to 2,500 Migration API Get requests per minute. |
| [EDWMigration Service Other Requests per minute](https://console.cloud.google.com/iam-admin/quotas?service=bigquerymigration.googleapis.com&metric=bigquerymigration.googleapis.com/edwmigration_service_other_requests) | **Metric:**`bigquerymigration.googleapis.com/edwmigration_service_other_requests`<br>**Quota ID:**`OtherRequestsPerMinutePerProject` | 25 requests | Your project can make up to 25 other Migration API requests per minute. |
| [EDWMigration Service Other Requests per minute per user](https://console.cloud.google.com/iam-admin/quotas?service=bigquerymigration.googleapis.com&metric=bigquerymigration.googleapis.com/edwmigration_service_other_requests) | **Metric:**`bigquerymigration.googleapis.com/edwmigration_service_other_requests`<br>**Quota ID:**`OtherRequestsPerMinutePerProjectPerUser` | 5 requests | Each user can make up to 5 other Migration API requests per minute. |
| [Interactive SQL translation requests per minute](https://console.cloud.google.com/iam-admin/quotas?service=bigquerymigration.googleapis.com&metric=bigquerymigration.googleapis.com/sql_translation_translate_requests) | **Metric:**`bigquerymigration.googleapis.com/sql_translation_translate_requests`<br>**Quota ID:**`TranslationRequestsPerMinutePerProject` | 200 requests | Your project can make up to 200 SQL translation service requests per<br> minute. |
| [Interactive SQL translation requests per minute per user](https://console.cloud.google.com/iam-admin/quotas?service=bigquerymigration.googleapis.com&metric=bigquerymigration.googleapis.com/sql_translation_translate_requests) | **Metric:**`bigquerymigration.googleapis.com/sql_translation_translate_requests`<br>**Quota ID:**`TranslationRequestsPerMinutePerProjectPerUser` | 50 requests | Each user can make up to 50 SQL translation service requests per minute. |

The following system limits apply to the
[BigQuery Migration API](https://docs.cloud.google.com/bigquery/docs/reference/migration/rpc):

| System limit | Value | Notes |
| --- | --- | --- |
| Individual file size for batch SQL translation | 10 MB | Each individual source and metadata file can be up to 10 MB.<br> This limit does not apply to the metadata zip file produced by the<br> BigQuery migration extractor tool. |
| Total size of source files for batch SQL translation | 1 GB | The total size of all input files uploaded to Cloud Storage<br> can be up to 1 GB. This includes all source files, and all metadata<br> files if you choose to include them. |
| Input string size for interactive SQL translation | 1 MB | The string that you enter for interactive SQL translation must not<br> exceed 1 MB. When running interactive translations using the Translation<br> API, this limit applies to the total size of all string inputs. |
| Maximum configuration file size for interactive SQL translation | 50 MB | Individual metadata files (compressed) and YAML config files in<br> Cloud Storage must not exceed 50 MB. If the file size exceeds 50 MB,<br> the interactive translator skips that configuration file during<br> translation and produces an error message. One method to reduce the<br> metadata file size is to use the `—database` or `–schema`<br> flags to filter on databases when you [generate the metadata](https://docs.cloud.google.com/bigquery/docs/generate-metadata#run-dumper). |
| Maximum number of Gemini suggestions per hour | 1,000 (can accumulate up to 10,000 if not used) | If necessary, you can request a quota increase by contacting<br> [Cloud Customer Care](https://cloud.google.com/support-hub). |

### BigQuery Reservation API

The following quotas apply to
[BigQuery Reservation API](https://docs.cloud.google.com/bigquery/docs/reference/reservations/rpc) requests:

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [Requests per minute per region](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/requests) | **Metric:**`bigqueryreservation.googleapis.com/requests`<br>**Quota ID:**`RequestsPerMinutePerProjectPerRegion` | 100 requests | Your project can make a total of up to 100 calls to BigQuery Reservation API<br> methods per minute per region. |
| [Number of `SearchAllAssignments` calls per minute per region](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/search_all_assignments_requests) | **Metric:**`bigqueryreservation.googleapis.com/search_all_assignments_requests`<br>**Quota ID:**`SearchAllAssignmentsRequestsPerMinutePerProjectPerRegion` | 100 requests | Your project can make up to 100 calls to the<br> [`SearchAllAssignments`](https://docs.cloud.google.com/bigquery/docs/reference/reservations/rest/v1/projects.locations/searchAllAssignments) method per minute per region. |
| [Requests for `SearchAllAssignments` per minute per region per user](https://console.cloud.google.com/iam-admin/quotas?service=bigqueryreservation.googleapis.com&metric=bigqueryreservation.googleapis.com/search_all_assignments_requests) | **Metric:**`bigqueryreservation.googleapis.com/search_all_assignments_requests`<br>**Quota ID:**`SearchAllAssignmentsRequestsPerMinutePerProjectPerUserPerRegion` | 10 requests | Each user can make up to 10 calls to the<br> [`SearchAllAssignments`](https://docs.cloud.google.com/bigquery/docs/reference/reservations/rest/v1/projects.locations/searchAllAssignments) method per minute per region. |

### BigQuery Data Policy API

The following limits apply for
the [Data Policy API](https://docs.cloud.google.com/bigquery/docs/reference/bigquerydatapolicy/rest)
( [preview](https://cloud.google.com/products/#product-launch-stages)):

| System limit | Default | Notes |
| --- | --- | --- |
| Maximum number of<br> [`dataPolicies.list`](https://docs.cloud.google.com/bigquery/docs/reference/bigquerydatapolicy/rest/v1beta1/projects.locations.dataPolicies/list)<br> calls. | 400 requests per minute per project<br> 600 requests per minute per organization |  |
| Maximum number of [`dataPolicies.testIamPermissions`](https://docs.cloud.google.com/bigquery/docs/reference/bigquerydatapolicy/rest/v1beta1/projects.locations.dataPolicies/testIamPermissions) calls. | 400 requests per minute per project<br> 600 requests per minute per organization |  |
| Maximum number of read requests. | 1200 requests per minute per project<br> 1800 requests per minute per organization | This includes calls to<br> [`dataPolicies.get`](https://docs.cloud.google.com/bigquery/docs/reference/bigquerydatapolicy/rest/v1beta1/projects.locations.dataPolicies/get)<br> and<br> [`dataPolicies.getIamPolicy`](https://docs.cloud.google.com/bigquery/docs/reference/bigquerydatapolicy/rest/v1beta1/projects.locations.dataPolicies/getIamPolicy). |
| Maximum number of write requests. | 600 requests per minute per project<br> 900 requests per minute per organization | This includes calls to:<br> <br>- [`dataPolicies.create`](https://docs.cloud.google.com/bigquery/docs/reference/bigquerydatapolicy/rest/v1beta1/projects.locations.dataPolicies/create)<br>- [`dataPolicies.delete`](https://docs.cloud.google.com/bigquery/docs/reference/bigquerydatapolicy/rest/v1beta1/projects.locations.dataPolicies/delete)<br>- [`dataPolicies.setIamPolicy`](https://docs.cloud.google.com/bigquery/docs/reference/bigquerydatapolicy/rest/v1beta1/projects.locations.dataPolicies/setIamPolicy)<br>- [`dataPolicies.patch`](https://docs.cloud.google.com/bigquery/docs/reference/bigquerydatapolicy/rest/v1beta1/projects.locations.dataPolicies/patch) |

### IAM API

The following quotas apply when you use
[Identity and Access Management](https://docs.cloud.google.com/iam/docs)
features in BigQuery to retrieve and set IAM
policies, and to test IAM permissions.
[Data control language (DCL) statements](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-control-language)
count towards `SetIAMPolicy` quota.

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [`IamPolicy` requests per minute per user](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/iam_policy_requests) | **Metric:**`bigquery.googleapis.com/iam_policy_requests`<br>**Quota ID:**`IamPolicyRequestsPerMinutePerUser` | 1,500 requests per minute per user | Each user can make up to 1,500 requests per minute per project. |
| [`IamPolicy` requests per minute per project](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/iam_policy_requests) | **Metric:**`bigquery.googleapis.com/iam_policy_requests`<br>**Quota ID:**`IamPolicyRequestsPerMinutePerProject` | 3,000 requests per minute per project | Your project can make up to 3,000 requests per minute. |
| [Single-region `SetIAMPolicy` requests per minute per project](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/set_iam_policy_requests) | **Metric:**`bigquery.googleapis.com/set_iam_policy_requests`<br>**Quota ID:**`SetIamPolicyRequestsPerMinutePerProject` | 1,000 requests per minute per project | Your [single-region](https://docs.cloud.google.com/bigquery/docs/locations#regions) project can make up to 1,000 requests per<br> minute. |
| [Multi-region `SetIAMPolicy` requests per minute per project](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/set_iam_policy_requests_global) | **Metric:**`bigquery.googleapis.com/set_iam_policy_requests_global`<br>**Quota ID:**`SetIamPolicyRequestsPerMinutePerProjectGlobal` | 2,000 requests per minute per project | Your [multi-region](https://docs.cloud.google.com/bigquery/docs/locations#multi-regions) project can make up to 2,000 requests per minute. |
| [Omni-region `SetIAMPolicy` requests per minute per project](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/set_iam_policy_requests_aws-us-east-1) | **Metric:**`bigquery.googleapis.com/set_iam_policy_requests_OMNI_REGION` (for example, `bigquery.googleapis.com/set_iam_policy_requests_aws-us-east-1`)<br>**Quota ID:**`SetIamPolicyRequestsPerMinutePerProjectOMNI_REGION` (for example, `SetIamPolicyRequestsPerMinutePerProjectAwsUsEast1`) | 200 requests per minute per project | Your [Omni-region](https://docs.cloud.google.com/bigquery/docs/locations#omni-loc) project can make up to 200 requests per minute. |

### Storage Read API

The following quotas apply to
[BigQuery Storage Read API](https://docs.cloud.google.com/bigquery/docs/reference/storage) requests:

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [Read data plane requests per minute per user](https://console.cloud.google.com/iam-admin/quotas?service=bigquerystorage.googleapis.com&metric=bigquerystorage.googleapis.com/data_plane_requests) | **Metric:**`bigquerystorage.googleapis.com/data_plane_requests`<br>**Quota ID:**`DataPlaneRequestsPerMinutePerProjectPerUser` | 25,000 requests | Each user can make up to 25,000 `ReadRows` calls per minute<br> per project. |
| [Maximum concurrent read connections](https://console.cloud.google.com/iam-admin/quotas?service=bigquerystorage.googleapis.com&metric=bigquerystorage.googleapis.com/read/max_concurrent_connections_us) | **Metrics:**`bigquerystorage.googleapis.com/read/max_concurrent_connections_us`, `bigquerystorage.googleapis.com/read/max_concurrent_connections_eu`, `bigquerystorage.googleapis.com/read/max_concurrent_connections_region`<br>**Quota IDs:**`MaxConcurrentReadConnectionsPerProjectUS`, `MaxConcurrentReadConnectionsPerProjectEU`, `MaxConcurrentReadConnectionsPerProjectRegion` | 2,000 in multi-regions; 400 in regions | Maximum number of concurrent `ReadRows` connections per project.<br> The default is 2,000 connections in the `us` and `eu`<br> multi-regions, and 400 connections in other regions.<br> <br> Actual connection availability can fluctuate based on overall region-wide<br> service load and demand. This dynamic adjustment ensures fair resource<br> distribution and maintains service stability for all users.<br> When a stream is closed for fairness or when you reach the connection<br> limit, you receive a `RESOURCE_EXHAUSTED` error (HTTP 429).<br> <br> Quota increase requests (QIRs) are reviewed based on the project's past<br> usage patterns and the general availability of resources within the region. |
| [Read control plane requests per minute per user](https://console.cloud.google.com/iam-admin/quotas?service=bigquerystorage.googleapis.com&metric=bigquerystorage.googleapis.com/control_plane_requests) | **Metric:**`bigquerystorage.googleapis.com/control_plane_requests`<br>**Quota ID:**`ControlPlaneRequestsPerMinutePerProjectPerUser` | 5,000 requests | Each user can make up to 5,000 Storage Read API metadata<br> operation calls per minute per project. The metadata calls include the<br> `CreateReadSession` and `SplitReadStream` methods. |

The following system limits apply to
[BigQuery Storage Read API](https://docs.cloud.google.com/bigquery/docs/reference/storage) requests:

| System limit | Value | Notes |
| --- | --- | --- |
| Maximum row/filter length | 1 MB | When you use the Storage Read API<br> `CreateReadSession` call, you are limited to a maximum length<br> of 1 MB for each row or filter. |
| Maximum serialized data size | 128 MB | When you use the Storage Read API `ReadRows`<br> call, the serialized representation of the data in an individual<br> `ReadRowsResponse` message cannot be larger than 128 MB. |
| Maximum per-stream memory usage | 1.5 GB | The maximum per-stream memory is approximate because the limit is based<br> on the internal representation of the row data. Streams utilizing more<br> than 1.5 GB memory for a single row might fail. For more information, see<br> [Troubleshoot resources exceeded issues](https://docs.cloud.google.com/bigquery/docs/troubleshoot-queries#ts-resources-exceeded). |

### Storage Write API (gRPC)

The following quotas apply to
[Storage Write API (gRPC)](https://docs.cloud.google.com/bigquery/docs/write-api) requests. The following quotas can be applied at the folder level. These quotas are then aggregated and shared across all child projects. To enable this configuration, contact [Cloud Customer Care](https://console.cloud.google.com/support/).

If you plan to [request a quota adjustment](https://docs.cloud.google.com/docs/quotas/help/request_increase),
include the quota error message in your request to expedite processing.
BigQuery might reduce your provisioned quota if your quota is
significantly under-utilized for more than one year.

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [Concurrent write connections](https://console.cloud.google.com/iam-admin/quotas?service=bigquerystorage.googleapis.com&metric=bigquerystorage.googleapis.com/write/max_active_streams) | **Metrics:**`bigquerystorage.googleapis.com/write/max_active_streams`, `bigquerystorage.googleapis.com/write/max_active_streams_eu`, `bigquerystorage.googleapis.com/write/max_active_streams_region`<br>**Quota IDs:**`ConcurrentWriteConnectionsPerProject`, `ConcurrentWriteConnectionsPerProjectEU`, `ConcurrentWriteConnectionsPerProjectRegion` | 5,000 in a region; 20,000 in a multi-region | The concurrent connections quota is based on the client project that initiates the Storage Write API (gRPC) request, not the project containing the BigQuery dataset resource. The initiating project is the project associated with the [API key](https://docs.cloud.google.com/docs/authentication/api-keys) or the [service account](https://docs.cloud.google.com/iam/docs/understanding-service-accounts). Your project can operate on 5,000 concurrent connections in a region, or 20,000 concurrent connections in the `US` and `EU` multi-regions.<br>A connection should be long lived and used to send as many requests<br>as possible. Use of short-lived connections is discouraged and could<br>cause inflated concurrent connection quota usage. For quota accounting<br>purposes, we suggest a connection lifetime of at least several minutes.<br>When you use the [default stream](https://docs.cloud.google.com/bigquery/docs/write-api#default_stream)<br>in Java or Go, we recommend using<br>[Storage Write API (gRPC) multiplexing](https://docs.cloud.google.com/bigquery/docs/write-api-best-practices#connection_pool_management)<br>to write to multiple destination tables with shared connections in order<br>to reduce the number of overall connections that are needed. If you are<br>using the [Beam\<br>connector with at-least-once semantics](https://beam.apache.org/documentation/io/built-in/google-bigquery/#at-least-once-semantics), you can set<br>[UseStorageApiConnectionPool](https://beam.apache.org/releases/javadoc/current/org/apache/beam/sdk/io/gcp/bigquery/BigQueryOptions.html#setUseStorageApiConnectionPool-java.lang.Boolean-)<br>to `TRUE` to enable multiplexing.<br>You can view usage quota and limits metrics for your projects in<br>[Cloud Monitoring](https://docs.cloud.google.com/bigquery/docs/monitoring-dashboard#view_quota_usage_and_limits). Select the concurrent connections limit name based on your region. The options are `ConcurrentWriteConnectionsPerProject`, `ConcurrentWriteConnectionsPerProjectEU`, and `ConcurrentWriteConnectionsPerProjectRegion` for `us`, `eu`, and other regions, respectively.<br> <br>It is strongly recommended that you set up [alerts](https://docs.cloud.google.com/monitoring/alerts/using-quota-metrics) to monitor your quota usage and limits. In addition, if your traffic patterns experience spikes and/or regular organic growth, it might be beneficial to consider over-provisioning your quota by 25 - 50% in order to handle unexpected demand. |
| [Throughput](https://console.cloud.google.com/iam-admin/quotas?service=bigquerystorage.googleapis.com&metric=bigquerystorage.googleapis.com/write/append_bytes) | **Metrics:**`bigquerystorage.googleapis.com/write/append_bytes`, `bigquerystorage.googleapis.com/write/append_bytes_eu`, `bigquerystorage.googleapis.com/write/append_bytes_region`<br>**Quota IDs:**`AppendBytesThroughputPerProject`, `AppendBytesThroughputPerProjectEU`, `AppendBytesThroughputPerProjectRegion` | 3 GB per second throughput in multi-regions; 300 MB per second in<br> regions | You can stream up to 3 GBps in the `us` and<br> `eu` multi-regions, and 300 MBps in other regions per project.<br> <br>You can view usage quota and limits metrics for your projects in<br>[Cloud Monitoring](https://docs.cloud.google.com/bigquery/docs/monitoring-dashboard#view_quota_usage_and_limits). Select the throughput limit name based on your region. The options are `AppendBytesThroughputPerProject`, `AppendBytesThroughputPerProjectEU`, and `AppendBytesThroughputPerProjectRegion` for `us`, `eu`, and other regions, respectively. Write throughput quota is metered based on the project where the target dataset resides, not the client project.<br> <br>It is strongly recommended that you set up [alerts](https://docs.cloud.google.com/monitoring/alerts/using-quota-metrics) to monitor your quota usage and limits. In addition, if your traffic patterns experience spikes and/or regular organic growth, it might be beneficial to consider over-provisioning your quota by 25 - 50% in order to handle unexpected demand. |
| [`CreateWriteStream` requests](https://console.cloud.google.com/iam-admin/quotas?service=bigquerystorage.googleapis.com&metric=bigquerystorage.googleapis.com/write/create_stream_requests) | **Metrics:**`bigquerystorage.googleapis.com/write/create_stream_requests`, `bigquerystorage.googleapis.com/write/create_stream_requests_eu`, `bigquerystorage.googleapis.com/write/create_stream_requests_region`<br>**Quota IDs:**`CreateWriteStreamRequestsPerMinutePerProject`, `CreateWriteStreamRequestsPerMinutePerProjectEU`, `CreateWriteStreamRequestsPerMinutePerProjectRegion` | 10,000 streams every hour, per project per region | You can call `CreateWriteStream` up to 10,000 times per hour<br> per project per region. Consider using the<br> [default stream](https://docs.cloud.google.com/bigquery/docs/write-api#default_stream)<br> if you don't need exactly-once semantics.<br> This quota is per hour but the metric shown in the<br> Google Cloud console is per minute. |
| [Pending stream bytes](https://console.cloud.google.com/iam-admin/quotas?service=bigquerystorage.googleapis.com&metric=bigquerystorage.googleapis.com/write/pending_stream_bytes) | **Metrics:**`bigquerystorage.googleapis.com/write/pending_stream_bytes`, `bigquerystorage.googleapis.com/write/pending_stream_bytes_eu`, `bigquerystorage.googleapis.com/write/pending_stream_bytes_region`<br>**Quota IDs:**`PendingWriteStreamBytesPerProject`, `PendingWriteStreamBytesPerProjectEU`, `PendingWriteStreamBytesPerProjectRegion` | 10 TB in multi-regions; 1 TB in regions | For every commit that you trigger, you can commit up to 10 TB in<br> the `us` and `eu` multi-regions, and<br> 1 TB in other regions. There is no quota reporting on this quota. |

The following system limits apply to
[Storage Write API (gRPC)](https://docs.cloud.google.com/bigquery/docs/write-api) requests:

| System limit | Value | Notes |
| --- | --- | --- |
| Batch commits | 10,000 streams per table | You can commit up to 10,000 streams in each<br> `BatchCommitWriteStreams` call. |
| `AppendRows`<br> request size | 20 MB | The maximum request size is 20 MB. |

## Streaming inserts

The following quotas and limits apply when you stream data into
BigQuery by using the
[BigQuery Storage Write API (REST)](https://docs.cloud.google.com/bigquery/docs/streaming-data-into-bigquery).
For information about strategies to stay within these limits, see
[Troubleshooting quota errors](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas#ts-streaming-insert-quota).
If you exceed these quotas, BigQuery returns a `quotaExceeded` error.
BigQuery might reduce your provisioned quota if your quota is
significantly under-utilized for more than one year.

| Quota | Metric and quota ID | Default | Notes |
| --- | --- | --- | --- |
| [Maximum bytes per second per project in the `us` and `eu` multi-regions](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/streaming/insert_bytes_us) | **Metrics:**`bigquery.googleapis.com/quota/streaming/insert_bytes_us`, `bigquery.googleapis.com/quota/streaming/insert_bytes_eu`<br>**Quota IDs:**`StreamingInsertBytesPerSecondUs`, `StreamingInsertBytesPerSecondEu` | 1 GB per second | Your project can stream up to 1 GB per second. This quota is<br>cumulative within a given multi-region. In other words, the sum of<br>bytes per second streamed to all tables for a given project within a<br>multi-region is limited to 1 GB. Exceeding this limit causes<br>`quotaExceeded` errors.<br> <br>If necessary, you can request a quota increase by contacting<br>[Cloud Customer Care](https://cloud.google.com/support-hub). Request any increase as<br>early as possible, at minimum two weeks before you need it. Quota<br>increase takes time to become available, especially in the case of<br>a significant increase. |
| [Maximum bytes per second per project in all other locations](https://console.cloud.google.com/iam-admin/quotas?service=bigquery.googleapis.com&metric=bigquery.googleapis.com/quota/streaming/insert_bytes) | **Metric:**`bigquery.googleapis.com/quota/streaming/insert_bytes`<br>**Quota ID:**`StreamingInsertBytesPerSecond` | 300 MB per second | Your project can stream up to 300 MB per second in all locations<br>except the `us` and `eu` multi-regions. This<br>quota is cumulative within a given multi-region. In other words, the<br>sum of bytes per second streamed to all tables for a given project<br>within a region is limited to 300 MB. Exceeding this limit causes<br>`quotaExceeded` errors.<br> <br>If necessary, you can request a quota increase by contacting<br>[Cloud Customer Care](https://cloud.google.com/support-hub). Request any increase as<br>early as possible, at minimum two weeks before you need it. Quota<br>increase takes time to become available, especially in the case of<br>a significant increase. |

The following system limits apply when you stream data into
BigQuery by using the
[BigQuery Storage Write API (REST)](https://docs.cloud.google.com/bigquery/docs/streaming-data-into-bigquery):

| System limit | Value | Notes |
| --- | --- | --- |
| Maximum row size | 10 MB | Exceeding this value causes `invalid` errors. |
| HTTP request size limit | 10 MB | Exceeding this value causes `invalid` errors. Internally the<br> request is translated from HTTP JSON into an internal data structure.<br> The translated data structure has its own enforced size limit. It's hard<br> to predict the size of the resulting internal data structure, but if you<br> keep your HTTP requests to 10 MB or less, the chance of hitting the<br> internal limit is low. |
| Maximum rows per request | 50,000 rows | A maximum of 500 rows is recommended. Batching can increase performance<br> and throughput to a point, but at the cost of per-request latency.<br> Too few rows per request and the overhead of each request can make<br> ingestion inefficient. Too many rows per request and the throughput can<br> drop. Experiment with representative data (schema and data sizes)<br> to determine the ideal batch size for your data. |
| `insertId` field length | 128 characters | Exceeding this value causes `invalid` errors. |

For additional streaming quota, see
[Request a quota increase](https://docs.cloud.google.com/bigquery/quotas#requesting_a_quota_increase).

## Bandwidth

The following quotas apply to the [cross-region dataset\
replication](https://docs.cloud.google.com/bigquery/docs/data-replication#dataset_replication) bandwidth:

| Quota | Default | Notes |
| --- | --- | --- |
| Maximum initial backfill cross-region dataset replication bandwidth for each<br> [region](https://docs.cloud.google.com/bigquery/docs/locations#regions)<br> that has cross-region data egress from the primary replica to secondary<br> replicas. | 10 physical GiBps per region per organization |  |
| Maximum ongoing cross-region dataset replication bandwidth for each<br> [region](https://docs.cloud.google.com/bigquery/docs/locations#regions)<br> that has cross-region data egress from the primary replica to secondary<br> replicas. | 5 physical GiBps per region per organization |  |
| Maximum turbo cross-region dataset replication bandwidth for each<br> [region](https://docs.cloud.google.com/bigquery/docs/locations#regions)<br> that has cross-region data egress from the primary replica to secondary<br> replicas. | 5 physical GiBps per region per organization | Turbo cross-region dataset replication bandwidth quota doesn't apply to the initial<br> backfill operation. |

When a project's cross-region dataset replication bandwidth exceeds a certain quota, cross-region dataset replication from
affected projects might stop with the `rateLimitExceeded` error that
includes details of the exceeded quota.

The following quotas apply to the cross region table copy bandwidth:

| Quota | Default | Notes |
| --- | --- | --- |
| Maximum copy bandwidth for each<br> [region](https://docs.cloud.google.com/bigquery/docs/locations#regions)<br> that has cross-region data egress from the source table to the destination table. | 2 physical GiBps per region pair per organization. |  |

Was this helpful?