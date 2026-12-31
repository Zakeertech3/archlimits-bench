# Amazon S3 multipart upload limits

[PDF](https://docs.aws.amazon.com/pdfs/AmazonS3/latest/userguide/s3-userguide.pdf#qfacts "Download PDF")

[RSS](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-userguide-rss-updates.rss "Subscribe to RSS")

[Markdown](https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.md "Download Markdown")

Up-to-date AWS docs, tested procedures, and IAM guardrails via a single setup prompt in your AI coding agent.

Focus mode

Amazon S3 multipart upload limits - Amazon Simple Storage Service

Multipart upload allows you to upload a single object as a set of parts. Each part is a
contiguous portion of the object's data. After all parts of your object are uploaded, Amazon S3
assembles these parts and creates the object. In general, when your object size reaches 100
MB, you should consider using multipart uploads instead of uploading the object in a single
operation. For more information about multipart uploads, see [Uploading and copying objects using multipart upload in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html).

The following table provides multipart upload core specifications. These include maximum
object size, maximum number of parts, maximum part size, and more. There is no minimum size
limit on the last part of your multipart upload.

| Item | Specification |
| --- | --- |
| Maximum object size | 48.8 TiB |
| Maximum number of parts per upload | 10,000 |
| Part numbers | 1 to 10,000 (inclusive) |
| Part size | 5 MiB to 5 GiB. There is no minimum size limit on the last part of your multipart<br> upload. |
| Maximum number of parts returned for a list parts request | 1000 |
| Maximum number of multipart uploads returned in a list multipart uploads<br> request | 1000 |

[Document Conventions](https://docs.aws.amazon.com/general/latest/gr/docconventions.html)

Upload an object through multipart upload and
verify its data integrity

Making conditional requests

- Recommended tasks




















### How to











[upload objects and folders to Amazon S3![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/3E90S2H5LmKUOOc7RhoTeUsg6xenFvcK2y7-cHcCoMOjDWVTEpyP8g==/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cqfacts.html/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cupload-objects.html)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html)























### Learn about











[Best practices for uploading streams to Amazon S3![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/3E90S2H5LmKUOOc7RhoTeUsg6xenFvcK2y7-cHcCoMOjDWVTEpyP8g==/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cqfacts.html/https:%7C%7Cdocs.aws.amazon.com%7Csdk-for-java%7Clatest%7Cdeveloper-guide%7Cbest-practices-s3-uploads.html)](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/best-practices-s3-uploads.html)



[Amazon S3 multipart upload details![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/3E90S2H5LmKUOOc7RhoTeUsg6xenFvcK2y7-cHcCoMOjDWVTEpyP8g==/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cqfacts.html/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cmpuoverview.html)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html)



[migration cutover best practices![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/3E90S2H5LmKUOOc7RhoTeUsg6xenFvcK2y7-cHcCoMOjDWVTEpyP8g==/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cqfacts.html/https:%7C%7Cdocs.aws.amazon.com%7Cprescriptive-guidance%7Clatest%7Cbest-practices-migration-cutover%7Ccutover-stage.html)](https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-migration-cutover/cutover-stage.html)

- Recently added to this guide












  - [Monitoring S3 Tables with Amazon EventBridge![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/new/impressions/null/3E90S2H5LmKUOOc7RhoTeUsg6xenFvcK2y7-cHcCoMOjDWVTEpyP8g==/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cqfacts.html/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cs3-tables-eventbridge.html)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-eventbridge.html)



    _December 16, 2026_

  - [Logging requests with server access logging for S3 Vectors![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/new/impressions/null/3E90S2H5LmKUOOc7RhoTeUsg6xenFvcK2y7-cHcCoMOjDWVTEpyP8g==/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cqfacts.html/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cs3-vectors-server-logs.html)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html)



    _December 11, 2026_

  - [Using S3 Tables replication metrics![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/new/impressions/null/3E90S2H5LmKUOOc7RhoTeUsg6xenFvcK2y7-cHcCoMOjDWVTEpyP8g==/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cqfacts.html/https:%7C%7Cdocs.aws.amazon.com%7CAmazonS3%7Clatest%7Cuserguide%7Cs3-tables-replication-metrics.html)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-replication-metrics.html)



    _December 8, 2026_

  - View all


- Did this page help you?


































[Provide feedback](https://docs.aws.amazon.com/feedback/doc-feedback.html?hidden_service_name=S3&topic_url=https%3A%2F%2Fdocs.aws.amazon.com%2FAmazonS3%2Flatest%2Fuserguide%2Fqfacts.html)


**Next topic:** [Making conditional requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-requests.html)

**Previous topic:** [Upload an object through multipart upload and\
verify its data integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tutorial-s3-mpu-additional-checksums.html)