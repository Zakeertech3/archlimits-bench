# Quotas and system limits    Stay organized with collections      Save and categorize content based on your preferences.

- On this page
- [Quotas](https://docs.cloud.google.com/tasks/docs/quotas#quotas)
- [System limits](https://docs.cloud.google.com/tasks/docs/quotas#limits)

Cloud Tasks uses quotas and system limits to help maintain fairness and
reduce spikes in resource use. Quotas and system limits restrict how much of a
resource your Google Cloud projects, folders, and organizations can use.

_Quotas_ have default values, but you can typically request
adjustments. _System limits_ are fixed values that can't be changed.

In most cases, if you try to use more of a resource than its quota or system
limit allows, the system blocks access, and your task fails.

For more information about quotas and system limits, see the
[Cloud Quotas overview](https://docs.cloud.google.com/docs/quotas/overview).

## Quotas

The following table describes the quotas for Cloud Tasks resources.

| Resource | Console quota name | Default value | Description |
| --- | --- | --- | --- |
| Maximum number of queues | **Number of queues per region** | 1,000 per region | The total number of queues (for both HTTP and App Engine targets)<br>that can exist in a project per region, including the default queue.<br>Queues that process tasks for App Engine targets must be in the<br>same region as the App Engine app. This is the quota for queues<br>created using Cloud Tasks API methods. Any queues created using<br>`queue.yaml`, however, are based on the older Task Queues<br>method. These queues continue to have an initial quota of 100. |
| API requests | **Requests per minute per region** | 6,000,000 per minute | The total number of API requests that can be made per minute.<br>Note that when<br>[creating a batch of tasks](https://docs.cloud.google.com/tasks/docs/create-tasks#create-batch-tasks)<br>(`batchCreate`) or<br>[deleting a batch of tasks](https://docs.cloud.google.com/tasks/docs/manage-queues-and-tasks#delete-batch-tasks)<br>(`batchDelete`), quota consumption is based on the number of<br>tasks in the batch. Each individual task in the batch counts as one<br>request against the API requests quota. |
| Force run task requests | **Run task requests per minute per region** | 60 per minute | The total number of<br> [`run task`](https://docs.cloud.google.com/tasks/docs/reference/rest/v2/projects.locations.queues.tasks/run)<br> requests per minute. This API is intended for manual debugging and is<br> unrelated to normal task execution. |
| List requests | **List group requests per minute per region** | 600 per minute | The total number of<br> [`list tasks`](https://docs.cloud.google.com/tasks/docs/reference/rest/v2/projects.locations.queues.tasks/list),<br> [`list queues`](https://docs.cloud.google.com/tasks/docs/reference/rest/v2/projects.locations.queues/list),<br> and [`list locations`](https://docs.cloud.google.com/tasks/docs/reference/rest/v2/projects.locations/list)<br> requests per minute. |

To adjust most quotas, use the Google Cloud console.
For more information, see
[Request a quota adjustment](https://docs.cloud.google.com/docs/quotas/help/request_increase).

## System limits

The following table describes the system limits for Cloud Tasks.

| Resource | Value | Description |
| --- | --- | --- |
| Queue dispatch rate | 500 tasks per second per queue | The maximum rate at which tasks can be dispatched from a queue. To<br> dispatch at higher rates, use multiple queues. |
| Maximum task size | 1 MiB | The maximum size of a task that can be added to a queue. |
| Maximum batch size | 10 MiB | The maximum size of a batch of tasks that can be added to a queue. |
| Maximum number of tasks created in a batch | 100 tasks | The maximum number of tasks that can be created in a single<br> `batchCreate` request. |
| Maximum number of tasks deleted in a batch | 1,000 tasks | The maximum number of tasks that can be deleted in a single<br> `batchDelete` request. |
| Task deduplication window | Up to 24 hours | The time period during which adding a task with the same name as a<br> recently deleted task will cause the service to reject it with an error.<br> This is the length of time that task deduplication remains in effect after<br> a task is deleted. |
| Batch operation deduplication window | 7 days | The time period during which batch operation IDs and their results are<br> persisted for deduplication. |
| Inactive queues | Inactive after 30 days | A queue is considered `INACTIVE` if no method calls are<br> made to it from any API, and it has had no task dispatches for this period. |
| Task dispatch deadline (request timeout) | - HTTP targets: 30 minutes (1,800 seconds)<br>- App Engine targets: up to 24 hours | The maximum duration that Cloud Tasks waits for a worker<br>to respond to a task request before canceling the request, marking the<br>attempt as a `DEADLINE_EXCEEDED` failure, and retrying the task<br>according to the configured<br>[retry policy](https://docs.cloud.google.com/tasks/docs/configuring-queues#retry):<br>- For<br>   [HTTP\<br>   targets](https://docs.cloud.google.com/tasks/docs/creating-http-target-tasks#handler), the default deadline is 10 minutes, and you can configure<br>   a [`dispatchDeadline`](https://docs.cloud.google.com/tasks/docs/reference/rest/v2/projects.locations.queues.tasks#Task.FIELDS.dispatch_deadline) from 15 seconds to 30 minutes (1,800<br>   seconds).<br>- For<br>   [App Engine targets](https://docs.cloud.google.com/tasks/docs/creating-appengine-handlers#timeouts), the default and maximum deadline<br>   depends on the service's scaling type: 10 minutes for standard<br>   environment automatic scaling, 24 hours for standard environment basic<br>   or manual scaling, and 60 minutes for the flexible environment<br>   (configurable from 15 seconds up to the scaling type's maximum<br>   timeout). |
| Maximum task retention | 31 days | The time between when a task is added to a queue and when it is<br> automatically deleted. |
| Maximum schedule time for a task | 30 days from current date and time | The maximum amount of time in the future that a task can be scheduled. |
| Queue re-creation | 3 days | The time you must wait after deleting a queue to re-create a queue with<br> the same name. |

Was this helpful?