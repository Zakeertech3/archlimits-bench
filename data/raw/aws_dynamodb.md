# Quotas in Amazon DynamoDB

[PDF](https://docs.aws.amazon.com/pdfs/amazondynamodb/latest/developerguide/dynamodb-dg.pdf#ServiceQuotas "Download PDF")

[RSS](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dynamodbupdates.rss "Subscribe to RSS")

[Markdown](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.md "Download Markdown")

Up-to-date AWS docs, tested procedures, and IAM guardrails via a single setup prompt in your AI coding agent.

Focus mode

Quotas in Amazon DynamoDB - Amazon DynamoDB

[Read/write throughput](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#default-limits-throughput-capacity-modes) [Reserved Capacity](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#reserved-capacity) [Tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-tables) [Global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#gt-limits-throughput) [Secondary indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-secondary-indexes) [Vector indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-vector-indexes) [Projected secondary index attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#projected-secondary-index-attributes) [DynamoDB Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-dynamodb-streams) [Import from Amazon S3](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#import-limits) [Table export to Amazon S3](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-table-export) [Bulk put items](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-bulk-put-items) [Backup and restore](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-backup-restore) [Contributor Insights](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#contributor-insights-quotas)

This section describes current quotas, formerly referred to as limits, within Amazon DynamoDB.
Each quota applies on a per-Region basis unless otherwise specified.

Note

All size measurements in DynamoDB use binary-based units. DynamoDB denotes 1 KB = 1024 bytes, 1 MB = 1024 KB, 1 GB = 1024 MB, 1 TB = 1024 GB.

## Topics

- [Read/write throughput](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#default-limits-throughput-capacity-modes)

- [Reserved Capacity](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#reserved-capacity)

- [Tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-tables)

- [Global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#gt-limits-throughput)

- [Secondary indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-secondary-indexes)

- [Vector indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-vector-indexes)

- [Projected secondary index attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#projected-secondary-index-attributes)

- [DynamoDB Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-dynamodb-streams)

- [Import from Amazon S3](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#import-limits)

- [Table export to Amazon S3](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-table-export)

- [Bulk put items](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-bulk-put-items)

- [Backup and restore](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-backup-restore)

- [Contributor Insights](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#contributor-insights-quotas)


## Read/write throughput

### Throughput default quotas

AWS places some default quotas on the throughput that your
account can provision and consume within a Region.

The account-level read throughput and account-level write
throughput quotas apply at the account level. These account-level quotas apply to
the sum of the provisioned throughput capacity for all your account’s tables and
global secondary indexes in a given Region. All the account's available throughput
can be provisioned for a single table or across multiple tables. These quotas only
apply to tables using the provisioned capacity mode.

The table-level read throughput and table-level write throughput
quotas apply differently to tables that use the provisioned capacity mode, and
tables that use the on-demand capacity mode.

For provisioned capacity mode tables and GSIs, the quota is the
maximum amount of read and write capacity units that can be provisioned for any
table or any of its GSIs in the Region. The total of any individual table and all
its GSIs must also remain below the account-level read and write throughput quota.
This is in addition to the requirement that the total of all provisioned tables and
their GSIs must remain below the account-level read and write throughput quota.

For on-demand capacity mode tables and GSIs, the table-level
quota is the maximum read and write capacity units that are available for any table,
or any individual GSI within that table. No account-level read and write throughput
quotas are applied to tables in on-demand mode.

Following are the throughput quotas that apply on your account,
by default.

Note

All capacity unit and request unit quotas are measured per second. For
example, a quota of 40,000 read capacity units means 40,000 reads per
second.

Note

You can request any number of read capacity units (RCU) or write capacity
units (WCU) for your DynamoDB tables through a service quota increase. The values
listed in the following table represent the initial default quotas. These are
not maximum limits for your tables.

| Throughput quota name | On-Demand | Provisioned | Adjustable |
| --- | --- | --- | --- |
| Per table | 40,000 read request units and 40,000 write request<br>units | 40,000 read capacity units and 40,000 write capacity<br>units | Yes |
| Per account | Not applicable | 80,000 read capacity units and 80,000 write capacity<br>units | Yes |
| Minimum throughput for any table or global secondary<br>index | Not applicable | 1 read capacity unit and 1 write capacity<br>unit | Yes |

### Increasing or decreasing throughput (for provisioned tables)

#### Increasing provisioned throughput

You can increase `ReadCapacityUnits` or
`WriteCapacityUnits` as often as necessary, using the AWS Management Console
or the `UpdateTable` operation. In a single call, you can increase
the provisioned throughput for a table, for any global secondary indexes on that
table, or for any combination of these. The new settings do not take effect
until the `UpdateTable` operation is complete.

You can't exceed your per-account quotas when you add provisioned capacity,
and DynamoDB doesn't allow you to increase provisioned capacity very rapidly. Aside
from these restrictions, you can increase the provisioned capacity for your
tables as high as you need. For more information about per-account quotas, see
the preceding section, [Throughput default quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#default-limits-throughput).

#### Decreasing provisioned throughput

For every table and global secondary index in an
`UpdateTable` operation, you can decrease
`ReadCapacityUnits` or `WriteCapacityUnits` (or both).
The new settings don't take effect until the `UpdateTable` operation
is complete.

There is a default quota on the number of provisioned
capacity decreases you can perform on your DynamoDB table per day. A day is defined
according to Universal Time Coordinated (UTC). You start each day with 4
available decreases. Each hour, 1 additional decrease becomes available, up to
the maximum of 4 available at any time. Over a full 24-hour day, this allows
you to decrease up to 27 times (4 in the first hour, plus 1 for
each of the remaining 23 hours).

Important

Table and global secondary index decrease limits are
decoupled, so any global secondary indexes for a particular table have their
own decrease limits. However, if a single request decreases the throughput
for a table and a global secondary index, it is rejected if either exceeds
the current limits. Requests are not partially processed.

###### Example

In the first 4 hours of a day, a table with a global secondary index can
be modified as follows:

- Decrease the table's `WriteCapacityUnits` or
`ReadCapacityUnits` (or both) four times.

- Decrease the `WriteCapacityUnits` or
`ReadCapacityUnits` (or both) of the global secondary
index four times.


At the end of that same day, the table and the global secondary index
throughput can potentially be decreased a total of 27 times each.

## Reserved Capacity

AWS places a default quota on the amount of active reserved capacity that your
account can purchase. The quota limit is a combination of reserved capacity for write
capacity units (WCUs) and read capacity units (RCUs).

| Reserved capacity quota | Active reserved capacity | Adjustable |
| --- | --- | --- |
| Per account | 1,000,000 provisioned capacity units (WCUs \_ RCUs) | Yes |

If you attempt to purchase more than 1,000,000 provisioned capacity units in a single
purchase, you will receive an error for this service quota limit. If you have active
reserved capacity and attempt to purchase additional reserved capacity that would result
in more than 1,000,000 active provisioned capacity units, you will receive an error for
this service quota limit.

## Tables

### Table size

There is no practical limit on a table's size. Tables are unconstrained in terms
of the number of items or the number of bytes.

### Maximum number of tables per account per region

For any AWS account, there is an initial quota of 2,500 tables per AWS
Region.

If you need more than 2,500 tables for a single account, please reach out to your
AWS account team to explore an increase up to a maximum of 10,000 tables. For more
than 10,000, the recommended best practice is to setup multiple accounts, each of
which can serve up to 10,000 tables.

## Global tables

The following default quotas apply when using global tables.

| Default global table quotas | On-Demand | Provisioned |
| --- | --- | --- |
| Number of MRSC global tables (See [Consistency modes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html#V2globaltables_HowItWorks.consistency-modes)) | 400 total MRSC global tables in any capacity<br>mode | 400 total MRSC global tables in any capacity<br>mode |
| Throughput per table configured for multi-Region eventual<br>consistency (MREC) | 40,000 read request units and 40,000 write request<br>units | 40,000 read capacity units and 40,000 write capacity<br>units |
| Throughput per table configured for multi-Region strong<br>consistency (MRSC) | 40,000 read request units and 40,000 write request<br>units | 40,000 read capacity units and 40,000 write capacity<br>units |
| Backfilled data for new replicas per account, per Region, per<br>day | 10 TB | 10 TB |

Note

There may be instances where you will need to request a quota limit increase
through AWS Support. If any of the following apply to you, please see [https://aws.amazon.com/support](https://aws.amazon.com/support):

- Global table throughput quotas must be equal to or greater than per table
throughput quotas for replica creation to succeed. There are separate global
table throughput quotas for MREC and MRSC global tables.

- If you are adding a replica or replicas to one destination Region within a
24-hour period with a combined total greater than 10TB, you must request a
service quota increase for your add replica data backfill quota.

- The table-level write throughput limit must be the same in every Region
that has a replica. If you raise the table-level write throughput limit above
the default in one Region, request a matching quota increase in every other
replica Region before you add a replica. Otherwise, replica creation may fail
with an error similar to the following:



  - Cannot create a replica of table 'example\_table' in region
     'example\_region\_A' because its exceeds your current account limit in
     region 'example\_region\_B'.


If you receive this error, make sure your table-level write throughput
limits match across all Regions where you are adding a replica. You can
adjust these limits yourself through the Service Quotas console. For the table-level
write throughput quota, see [Read/write throughput](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#default-limits-throughput-capacity-modes). If all Regions
match and you still receive the error, contact AWS Support at [https://aws.amazon.com/support](https://aws.amazon.com/support), because
additional allowlisting might be required.

## Secondary indexes

The following quotas apply to secondary indexes.

| Quota | Default | Adjustable |
| --- | --- | --- |
| Local secondary indexes per table | 5 | No |
| Global secondary indexes per table | 20 | Yes (contact AWS Support) |
| Maximum base table size for global secondary index creation without<br> allowlisting | 50 TB | Yes (contact AWS Support) |

## Vector indexes

The following quotas apply to vector indexes.

| Quota | Default | Adjustable |
| --- | --- | --- |
| Vector indexes per table | 5 | Yes, up to 20 (contact AWS Support) |
| Maximum dimensions per vector index | 4,096 | No |
| Maximum `TopK` per `SearchVectors`<br> request | 100 | No |
| Maximum partition keys (`HASH`) per vector index | 1 | No |
| Vector search rate per partition key | 1 GBps | Yes (contact AWS Support) |
| Vector index write rate per partition key | 10 MBps | Yes (contact AWS Support) |
| Number of inline filters per vector index | 18 | No |
| Maximum base table size for vector index creation without<br> allowlisting | 600 GB | Yes (contact AWS Support) |
| Concurrent vector index creations or deletions per table | 1 | No |

You can request an increase to a maximum of 20 vector indexes per table. Vector indexes
count toward the per-table quota for global secondary indexes, which has a default of
20\. For example, with the default quota, a table with 15 vector indexes can have up to 5
other global secondary indexes.

**Example.** With a 768-dimensional embedding
(such as Cohere Embed v3) and 1 KB of non-vector item data, each item is
approximately 4 KB. At this item size, the per-partition-key throughput limits
support approximately 250,000 vectors examined per second (1 GBps ÷ 4 KB) and
2,500 vector writes per second (10 MBps ÷ 4 KB). As the number of vectors in a
partition grows, each search examines more data and you will approach the search
limit sooner. Throughput scales linearly across partition key values. If your
workload exceeds these limits, contact AWS Support.

## Projected secondary index attributes

You can project up to 100 attributes combined for all of a table's local and global
secondary indexes. This quota only applies to user-specified projected
attributes.

For the `CreateTable` operation, if you specify a
`ProjectionType` of `INCLUDE`, the total count of attributes
specified in `NonKeyAttributes` summed across all secondary indexes must not
exceed 100. Projecting the same attribute name into two different indexes counts as two
distinct attributes toward the quota.

This quota doesn't apply to secondary indexes with a `ProjectionType` of
`KEYS_ONLY` or `ALL`.

## DynamoDB Streams

### Simultaneous readers of a shard in DynamoDB Streams

For single-Region tables that are not global tables, you can design for up to two
simultaneous processes to read from the same DynamoDB Streams shard at the same time. Exceeding
this limit can result in request throttling. For global tables, we recommend you
limit the number of simultaneous readers to one to avoid request throttling.

### Maximum write capacity for a table with DynamoDB Streams enabled

AWS places some default quotas on the write capacity for DynamoDB tables with DynamoDB
Streams enabled. These default quotas are applicable only for tables in provisioned
read/write capacity mode.

- Per table – 40,000 write capacity units


## Import from Amazon S3

DynamoDB Import from Amazon S3 can support up to 50 concurrent import jobs with a total import
source object size of 15TB at a time in us-east-1, us-west-2, and eu-west-1 regions. In
all other regions, up to 50 concurrent import tasks with a total size of 1TB is
supported. Each import job can take up to 50,000 Amazon S3 objects in all regions. For more
information on import and validation, see [import format quotas and validation](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.Validation.html#S3DataImport.Validation.limits).

For tables that have vector indexes, DynamoDB Import from Amazon S3 can support a total import
source object size of 250 GB at a time.

## Table export to Amazon S3

Full export: up to 300 concurrent export tasks, or up to a total of 100TB from all
in-flight table exports, can be exported. Both of these limits are checked before an
export is queued.

Incremental export: DynamoDB Incremental Export to Amazon S3 can support up to 300 concurrent
export jobs or up to a total of 100TB from all in-flight table exports. The export
period window limits are 15 minutes minimum and 24 hours maximum.

## Bulk put items

The following quotas apply to DynamoDB bulk put items operations.

| Quota | Value |
| --- | --- |
| Concurrent bulk put items operations, Standard performance tier | 5 per account |
| Concurrent bulk put items operations, Accelerated performance tier | 5 per account |
| Active bulk put items operations per table | 1 |
| Total input size per operation, Standard performance tier | 100 GB |
| Total input size per operation, Accelerated performance tier | 1 TB |
| Input objects per operation | 50,000 |
| Size of each input object | 5 GB |
| Minimum [MaxWriteRequestUnits](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_StartBulkPutItems.html#DDB-StartBulkPutItems-request-MaxWriteRequestUnits) | 1,024 |

DynamoDB counts the Standard and Accelerated performance tier concurrency quotas
separately, per account, per AWS Region. You can run up to 5 Standard operations and 5
Accelerated operations at the same time in one account and Region. DynamoDB checks both
concurrency quotas and the minimum `MaxWriteRequestUnits` value at the [StartBulkPutItems](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_StartBulkPutItems.html) call. A
request that exceeds a concurrency quota for the maximum allowable jobs per account
returns `LimitExceededException`, and no operation is created. A start on a
table that already has an operation in progress returns
`ResourceInUseException`. If several starts on the same table arrive at the
same time, each can return an operation ARN, and all but one then end
`FAILED` with `FailureCode``ResourceInUseException`.

DynamoDB enforces the remaining quotas after the start call succeeds, and an operation
that exceeds one of them ends `FAILED`. A total input size above the limit
for its performance tier ends the operation with `SizeLimitExceeded`, more
than 50,000 input objects ends it with `S3ObjectsCountLimitExceeded`, and an
input object larger than 5 GB ends it with `InputObjectTooLarge`.

For permissions and other considerations for bulk put items, see [Bulk put items considerations, quotas, and permissions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.Considerations.html).

## Backup and restore

DynamoDB supports up to 50 concurrent restores totaling 50 TB through DynamoDB on-demand or
continuous backups. AWS Backup supports up to 50 concurrent restores totaling 25
TB.

For tables that have vector indexes, DynamoDB supports restores totaling 250 GB through
DynamoDB on-demand or continuous backups. AWS Backup supports restores totaling 250
GB.

## Contributor Insights

When you enable Customer Insights on your DynamoDB table, you're still subject to
Contributor Insights rules limits. For more information, see [CloudWatch service quotas](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_limits.html).

[Document Conventions](https://docs.aws.amazon.com/general/latest/gr/docconventions.html)

Requesting a quota increase

Constraints

### View related pages

Abstracts generated by AI

Amazondynamodb › developerguide
[Constraints in Amazon DynamoDB![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CConstraints.html)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Constraints.html)
Reference guide for Amazon DynamoDB constraints including capacity units, item size limits, key lengths, secondary index rules, expression parameters, transaction limits, and API-specific quotas.

_February 4, 2025_

General › gr
[Amazon DynamoDB endpoints and quotas![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Cgeneral%7Clatest%7Cgr%7Cddb.html)](https://docs.aws.amazon.com/general/latest/gr/ddb.html)
Reference for Amazon DynamoDB service endpoints and service quotas, including DAX and DynamoDB Streams endpoints across all AWS Regions and GovCloud.

_August 6, 2023_

Amazondynamodb › developerguide
[Quotas and constraints for Amazon DynamoDB![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotasRevised.html)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotasRevised.html)
Explore Amazon DynamoDB service quotas and constraints, and learn how to view current quotas and request increases using the console or AWS CLI.

_February 4, 2025_

- On this page


- Recommended tasks




















### Learn about











[DynamoDB service endpoints and quotas![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Cgeneral%7Clatest%7Cgr%7Cddb.html)](https://docs.aws.amazon.com/general/latest/gr/ddb.html)



[DynamoDB partition key best practices![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7Cbp-partition-key-design.html)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-design.html)



[Amazon Transcribe service endpoints and quotas![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Cgeneral%7Clatest%7Cgr%7Ctranscribe.html)](https://docs.aws.amazon.com/general/latest/gr/transcribe.html)



[Amazon DynamoDB capacity modes and pricing![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Cwellarchitected%7Clatest%7Cserverless-applications-lens%7Ccapacity.html)](https://docs.aws.amazon.com/wellarchitected/latest/serverless-applications-lens/capacity.html)



[Amazon DynamoDB constraints and their technical…![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CConstraints.html)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Constraints.html)























### How to











[Request Service Quotas increase via console or CLI![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Cservicequotas%7Clatest%7Cuserguide%7Crequest-quota-increase.html)](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html)

- Recently added to this guide












  - [Multi-Region eventual consistency (MREC)![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/new/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7Cglobal-tables-mrec.html)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrec.html)



    _December 14, 2026_

  - [Multi-Region strong consistency (MRSC)![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/new/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7Cglobal-tables-mrsc.html)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrsc.html)



    _December 14, 2026_

  - [Using DynamoDB with AWS Glue Data Catalog and AWS Context![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/new/impressions/null/_dU7sAGijmhiF5_grFfCSoSS9brN0d4LyXirR_GHfkHkGY4eLIGyxA==/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7CServiceQuotas.html/https:%7C%7Cdocs.aws.amazon.com%7Camazondynamodb%7Clatest%7Cdeveloperguide%7Cddb-glue-catalog-context.html)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ddb-glue-catalog-context.html)



    _December 11, 2026_


- Did this page help you?


































[Provide feedback](https://docs.aws.amazon.com/feedback/doc-feedback.html?hidden_service_name=DynamoDB&topic_url=https%3A%2F%2Fdocs.aws.amazon.com%2Famazondynamodb%2Flatest%2Fdeveloperguide%2FServiceQuotas.html)


**Next topic:** [Constraints](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Constraints.html)

**Previous topic:** [Requesting a quota increase](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RequestingQuotaIncrease.html)