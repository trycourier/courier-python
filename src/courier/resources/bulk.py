# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional

import httpx

from ..types import bulk_add_users_params, bulk_create_job_params, bulk_list_users_params
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.bulk_create_job_response import BulkCreateJobResponse
from ..types.bulk_list_users_response import BulkListUsersResponse
from ..types.bulk_retrieve_job_response import BulkRetrieveJobResponse
from ..types.inbound_bulk_message_param import InboundBulkMessageParam
from ..types.inbound_bulk_message_user_param import InboundBulkMessageUserParam

__all__ = ["BulkResource", "AsyncBulkResource"]


class BulkResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> BulkResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/trycourier/courier-python#accessing-raw-response-data-eg-headers
        """
        return BulkResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BulkResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/trycourier/courier-python#with_streaming_response
        """
        return BulkResourceWithStreamingResponse(self)

    def add_users(
        self,
        job_id: str,
        *,
        users: Iterable[InboundBulkMessageUserParam],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Ingest user data into a Bulk Job.

        **Important**: For email-based bulk jobs, each user must include `profile.email`
        for provider routing to work correctly. The `to.email` field is not sufficient
        for email provider routing.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/bulk/{job_id}", job_id=job_id),
            body=maybe_transform({"users": users}, bulk_add_users_params.BulkAddUsersParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def create_job(
        self,
        *,
        message: InboundBulkMessageParam,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BulkCreateJobResponse:
        """
        Creates a bulk job that sends one message to many users.
        `{"message": {"event": "..."}}` sends the template an event maps to, to each
        user's `recipient`. To send a send-style message to each user's `to` instead,
        add `message.message` with a `template` or `content`: the job then ignores
        `message.event`, which is still required. Add users with `POST /bulk/{job_id}`,
        then start the job with `POST /bulk/{job_id}/run`.

        Args:
          message: The message every user in the job gets. By default the job sends the template
              that `event` maps to, to each user's `recipient`. Set `message` instead to send
              a send-style message (a `template` or `content`) to each user's `to`. `event` is
              still required then, but ignored.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/bulk",
            body=maybe_transform({"message": message}, bulk_create_job_params.BulkCreateJobParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BulkCreateJobResponse,
        )

    def list_users(
        self,
        job_id: str,
        *,
        cursor: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BulkListUsersResponse:
        """
        Returns the users ingested into a bulk job with paging, each carrying the status
        Courier recorded for it and the id of the message it produced.

        Args:
          cursor: A unique identifier that allows for fetching the next set of users added to the
              bulk job

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            path_template("/bulk/{job_id}/users", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"cursor": cursor}, bulk_list_users_params.BulkListUsersParams),
            ),
            cast_to=BulkListUsersResponse,
        )

    def retrieve_job(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BulkRetrieveJobResponse:
        """
        Returns a bulk job's message definition, its status — CREATED, PROCESSING,
        COMPLETED, or ERROR — and running counts of users received, messages enqueued,
        and failures. Poll it to follow a job through to completion.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            path_template("/bulk/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BulkRetrieveJobResponse,
        )

    def run_job(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Starts processing a bulk job, sending to every user ingested into it.

        Returns
        202 Accepted at once. The job runs asynchronously, so poll the job to watch its
        status and counts.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/bulk/{job_id}/run", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncBulkResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncBulkResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/trycourier/courier-python#accessing-raw-response-data-eg-headers
        """
        return AsyncBulkResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBulkResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/trycourier/courier-python#with_streaming_response
        """
        return AsyncBulkResourceWithStreamingResponse(self)

    async def add_users(
        self,
        job_id: str,
        *,
        users: Iterable[InboundBulkMessageUserParam],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Ingest user data into a Bulk Job.

        **Important**: For email-based bulk jobs, each user must include `profile.email`
        for provider routing to work correctly. The `to.email` field is not sufficient
        for email provider routing.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/bulk/{job_id}", job_id=job_id),
            body=await async_maybe_transform({"users": users}, bulk_add_users_params.BulkAddUsersParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def create_job(
        self,
        *,
        message: InboundBulkMessageParam,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BulkCreateJobResponse:
        """
        Creates a bulk job that sends one message to many users.
        `{"message": {"event": "..."}}` sends the template an event maps to, to each
        user's `recipient`. To send a send-style message to each user's `to` instead,
        add `message.message` with a `template` or `content`: the job then ignores
        `message.event`, which is still required. Add users with `POST /bulk/{job_id}`,
        then start the job with `POST /bulk/{job_id}/run`.

        Args:
          message: The message every user in the job gets. By default the job sends the template
              that `event` maps to, to each user's `recipient`. Set `message` instead to send
              a send-style message (a `template` or `content`) to each user's `to`. `event` is
              still required then, but ignored.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/bulk",
            body=await async_maybe_transform({"message": message}, bulk_create_job_params.BulkCreateJobParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BulkCreateJobResponse,
        )

    async def list_users(
        self,
        job_id: str,
        *,
        cursor: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BulkListUsersResponse:
        """
        Returns the users ingested into a bulk job with paging, each carrying the status
        Courier recorded for it and the id of the message it produced.

        Args:
          cursor: A unique identifier that allows for fetching the next set of users added to the
              bulk job

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            path_template("/bulk/{job_id}/users", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"cursor": cursor}, bulk_list_users_params.BulkListUsersParams),
            ),
            cast_to=BulkListUsersResponse,
        )

    async def retrieve_job(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BulkRetrieveJobResponse:
        """
        Returns a bulk job's message definition, its status — CREATED, PROCESSING,
        COMPLETED, or ERROR — and running counts of users received, messages enqueued,
        and failures. Poll it to follow a job through to completion.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            path_template("/bulk/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BulkRetrieveJobResponse,
        )

    async def run_job(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Starts processing a bulk job, sending to every user ingested into it.

        Returns
        202 Accepted at once. The job runs asynchronously, so poll the job to watch its
        status and counts.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/bulk/{job_id}/run", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class BulkResourceWithRawResponse:
    def __init__(self, bulk: BulkResource) -> None:
        self._bulk = bulk

        self.add_users = to_raw_response_wrapper(
            bulk.add_users,
        )
        self.create_job = to_raw_response_wrapper(
            bulk.create_job,
        )
        self.list_users = to_raw_response_wrapper(
            bulk.list_users,
        )
        self.retrieve_job = to_raw_response_wrapper(
            bulk.retrieve_job,
        )
        self.run_job = to_raw_response_wrapper(
            bulk.run_job,
        )


class AsyncBulkResourceWithRawResponse:
    def __init__(self, bulk: AsyncBulkResource) -> None:
        self._bulk = bulk

        self.add_users = async_to_raw_response_wrapper(
            bulk.add_users,
        )
        self.create_job = async_to_raw_response_wrapper(
            bulk.create_job,
        )
        self.list_users = async_to_raw_response_wrapper(
            bulk.list_users,
        )
        self.retrieve_job = async_to_raw_response_wrapper(
            bulk.retrieve_job,
        )
        self.run_job = async_to_raw_response_wrapper(
            bulk.run_job,
        )


class BulkResourceWithStreamingResponse:
    def __init__(self, bulk: BulkResource) -> None:
        self._bulk = bulk

        self.add_users = to_streamed_response_wrapper(
            bulk.add_users,
        )
        self.create_job = to_streamed_response_wrapper(
            bulk.create_job,
        )
        self.list_users = to_streamed_response_wrapper(
            bulk.list_users,
        )
        self.retrieve_job = to_streamed_response_wrapper(
            bulk.retrieve_job,
        )
        self.run_job = to_streamed_response_wrapper(
            bulk.run_job,
        )


class AsyncBulkResourceWithStreamingResponse:
    def __init__(self, bulk: AsyncBulkResource) -> None:
        self._bulk = bulk

        self.add_users = async_to_streamed_response_wrapper(
            bulk.add_users,
        )
        self.create_job = async_to_streamed_response_wrapper(
            bulk.create_job,
        )
        self.list_users = async_to_streamed_response_wrapper(
            bulk.list_users,
        )
        self.retrieve_job = async_to_streamed_response_wrapper(
            bulk.retrieve_job,
        )
        self.run_job = async_to_streamed_response_wrapper(
            bulk.run_job,
        )
