# Quotas and limits    Stay organized with collections      Save and categorize content based on your preferences.

- On this page
- [Quotas](https://docs.cloud.google.com/workflows/quotas#quotas)
- [Quota increase requests](https://docs.cloud.google.com/workflows/quotas#quota_requests)
- [Monitor quota usage](https://docs.cloud.google.com/workflows/quotas#quota_usage)
- [Step limits](https://docs.cloud.google.com/workflows/quotas#step_limits)
- [Parallel step limits](https://docs.cloud.google.com/workflows/quotas#parallel_steps)
- [Resource limits](https://docs.cloud.google.com/workflows/quotas#resource_limits)

Workflows uses quotas and system limits to help maintain fairness and
reduce spikes in resource use. Quotas and system limits restrict how much of a
resource your Google Cloud projects, folders, and organizations can use.

_Quotas_ have default values, but you can typically request
adjustments. _System limits_ are fixed values that can't be changed.

In most cases, if you try to use more of a resource than its quota or system
limit allows, the system blocks access, and your task fails.

For more information about quotas and system limits, see the
[Cloud Quotas overview](https://docs.cloud.google.com/docs/quotas/overview).

## Quotas

Workflows enforces the following quotas for each Google Cloud
project. You can [increase or decrease these quotas](https://docs.cloud.google.com/workflows/quotas#quota_requests):

| Quota | Description | Value |
| --- | --- | --- |
| Total workflows | The maximum number of workflows you can deploy per project | 10,000 |
| Concurrent executions | The maximum number of active workflow executions per region, per<br>project. Concurrent executions are executions that have started and not<br>yet completed or failed, including any that are waiting on callbacks or<br>are sleeping.<br>Once the quota is reached, and with execution backlogging enabled by<br>default (with some exceptions), executions are created in a<br>`QUEUED` state. If execution backlogging is disabled, or if<br>the quota for backlogged executions is reached, any new executions fail<br>with an HTTP `429 Too many requests` status code. For more<br>information, see<br>[Manage execution backlogging](https://docs.cloud.google.com/workflows/docs/executing-workflow#manage_execution_backlogging). | 10,000 |
| Backlogged executions | The maximum number of backlogged workflow executions per region, per<br> project.<br> <br>For more information, see<br>[Manage execution backlogging](https://docs.cloud.google.com/workflows/docs/executing-workflow#manage_execution_backlogging). | 100,000 |
| Workflow API requests | The maximum number of API requests (`create`,<br> `update`, `list`, `get`,<br> `delete`) from all workflows in your project<br> (per minute per location) | 1,200 |
| Execution API get requests | The maximum number of requests to [`get`](https://docs.cloud.google.com/workflows/docs/reference/executions/rest/v1/projects.locations.workflows.executions/get)<br> workflow executions from all workflows in your project (per minute per<br> location) | 6,000 |
| Execution API list requests | The maximum number of requests to<br> [`list`](https://docs.cloud.google.com/workflows/docs/reference/executions/rest/v1/projects.locations.workflows.executions/list)<br> workflow executions from all workflows in your project (per minute per<br> location) | 1,200 |
| Execution API write requests | The maximum number of requests to<br> [`create`](https://docs.cloud.google.com/workflows/docs/reference/executions/rest/v1/projects.locations.workflows.executions/create)<br> and<br> [`cancel`](https://docs.cloud.google.com/workflows/docs/reference/executions/rest/v1/projects.locations.workflows.executions/cancel)<br> workflow executions (including Eventarc-triggered<br> executions) from all workflows in your project (per minute per<br> location).<br>If Eventarc-triggered executions exceed this maximum, the<br>events are retried following the<br>[Eventarc retry\<br>policy](https://docs.cloud.google.com/eventarc/docs/retry-events). | 6,000 |
| Execution API get step entries requests | The maximum number of requests to<br> [`get`](https://docs.cloud.google.com/workflows/docs/reference/executions/rest/v1/projects.locations.workflows.executions.stepEntries/get)<br> a step entry from a workflow execution (per minute per location) | 6,000 |
| Execution API list step entries requests | The maximum number of requests to<br> [`list`](https://docs.cloud.google.com/workflows/docs/reference/executions/rest/v1/projects.locations.workflows.executions.stepEntries/list)<br> step entries from a workflow execution (per minute per location) | 1,200 |
| Execution API export data requests | The maximum number of requests to<br> [`export data`](https://docs.cloud.google.com/workflows/docs/reference/executions/rest/v1/projects.locations.workflows.executions/exportData)<br> from a workflow execution (per minute per location) | 10 |
| HTTP requests to<br> [callback endpoints](https://docs.cloud.google.com/workflows/docs/creating-callback-endpoints) | The maximum number of `SendHttpCallback` API requests made<br> on execution resources from all workflows in your project (per minute<br> per location) | 1,500 |
| Execution API list callback requests | The maximum number of requests to<br> [`list`](https://docs.cloud.google.com/workflows/docs/reference/executions/rest/v1/projects.locations.workflows.executions.callbacks/list)<br> callbacks from a workflow execution (per minute per location) | 300 |

## Quota increase requests

To increase or decrease quotas, use the Google Cloud console. For more information,
see [Requesting a higher quota](https://docs.cloud.google.com/docs/quota_detail/view_manage#requesting_higher_quota).

## Monitor quota usage

You can query and monitor quota usage metrics. For an example, see
[Monitor quota metrics](https://docs.cloud.google.com/workflows/docs/monitor#quota-metrics) which
demonstrates how to query the total consumed allocation quota for
Workflows. For information about how to monitor quota usage
metrics, see
[Chart and monitor quota metrics](https://docs.cloud.google.com/monitoring/alerts/using-quota-metrics).

## Step limits

Workflows enforces the following step limits for each workflow.
You can't request changes to these limits:

| Limit | Description | Value |
| --- | --- | --- |
| Assignments per step | The maximum number of<br> [assignments](https://docs.cloud.google.com/workflows/docs/reference/syntax/variables#assign-step)<br> that can be performed in a single step | 50 |
| Conditions per switch | The maximum number of conditions that can be evaluated in a single<br> [switch block](https://docs.cloud.google.com/workflows/docs/reference/syntax/conditions) | 50 |
| Maximum call stack depth | The maximum number of levels of calling functions; for example, when a<br> subworkflow calls itself or another subworkflow; or, standard library<br> function calls that in turn call other functions | 20 |
| Minimum steps | The minimum number of steps within a workflow | 1 |
| Maximum steps | The maximum number of steps that can be performed in a single workflow<br> execution<br>For more information about what is considered a step, see<br>[Optimize\<br>usage](https://docs.cloud.google.com/workflows/docs/best-practice#optimize-usage). | 100,000 |

## Parallel step limits

Workflows enforces the following limits when using parallel steps.
You can't request changes to these limits:

| Limit | Description | Value |
| --- | --- | --- |
| Branches per step | The maximum number of branches supported within a<br> [parallel step](https://docs.cloud.google.com/workflows/docs/reference/syntax/parallel-steps) | 10 |
| Parallel depth | The maximum depth that parallel steps can be nested | 2 |
| Concurrent branches and iterations | The maximum number of branches and iterations that can concurrently<br>execute within a single workflow execution before further branches and<br>iterations are automatically queued to wait for one or more running<br>threads to complete.<br>There is no total thread count limit; however, all other limits apply. | 20 |
| Uncaught exceptions within a parallel step | The maximum number of unhandled exceptions that can be raised during<br> the execution of the workflow (in total) | 100 |

## Resource limits

Workflows enforces the following usage limits. You can't request
changes to these limits:

| Limit | Description | Value |
| --- | --- | --- |
| Source code size | The maximum size of the YAML or JSON file that defines your workflow | 128 KB |
| Response size | The maximum size of an HTTP response (if saved to a variable, the<br> memory limit for variables applies) | 2 MB |
| HTTP request timeout | The maximum configurable duration for a single HTTP request. A<br>request that exceeds its timeout fails with a<br>`TimeoutError`:<br>- For [HTTP request](https://docs.cloud.google.com/workflows/docs/http-requests)<br>   steps (`http.get`, `http.post`,<br>   `http.request`, and other `http.*` calls), the<br>   default `timeout` is 300 seconds (5 minutes), and<br>   you can configure a `timeout` up to 1,800 seconds<br>   (30 minutes). Setting `timeout` longer than<br>   1,800 seconds raises a `ValueError`.<br>- For [connector](https://docs.cloud.google.com/workflows/docs/connectors#retries)<br>   calls, the default `connector_params.timeout` is<br>   1,800 seconds (30 minutes). If you configure a longer<br>   `connector_params.timeout` for retries or long-running<br>   operation polling (up to 1 year), each individual HTTP request is<br>   capped at 1,800 seconds. | 1,800 seconds (30 minutes) |
| Expression length | The maximum number of characters in a single<br> [expression](https://docs.cloud.google.com/workflows/docs/reference/syntax/expressions) | 400 characters |
| Data size | The maximum cumulative size for variables, arguments, and events: | 512 KB |
| - Maximum amount of memory that you can use for all<br>   [variables](https://docs.cloud.google.com/workflows/docs/reference/syntax/variables#variable-sizes)<br>   that you define in a single execution of a given workflow |
| - Maximum size of the<br>   [arguments](https://docs.cloud.google.com/workflows/docs/reference/syntax/runtime-args) you<br>   can pass when creating a workflow execution |
| - Maximum size of the Eventarc payload you can<br>   pass when triggering a workflow execution with<br>   [events](https://docs.cloud.google.com/workflows/docs/trigger-workflow-eventarc) |
| Maximum [string](https://docs.cloud.google.com/workflows/docs/reference/syntax/strings)<br> length in bytes using UTF-8 encoding | 256 KB |
| Environment variables | The maximum size for a<br> [user-defined\<br> environment variable](https://docs.cloud.google.com/workflows/docs/use-environment-variables) definition string<br> (`KEY=value`); a maximum of 20 variables can be defined | 4 KiB |
| Execution duration | The maximum duration (from start time to end time) for a workflow<br> execution; any workflow that passes this limit ends with a timeout<br> error | 1 year |
| Execution retention | The maximum retention period (after a workflow execution completes) of<br> an execution's history and results | 90 days |
| Deduplication window | The deduplication window to ensure exactly-once processing when<br> triggering a workflow execution with<br> [events](https://docs.cloud.google.com/workflows/docs/trigger-workflow-eventarc) | 24 hours |

Was this helpful?