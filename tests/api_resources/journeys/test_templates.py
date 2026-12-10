# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from courier import Courier, AsyncCourier
from tests.utils import assert_matches_type
from courier.types import (
    JourneyTemplateGetResponse,
    JourneyTemplateListResponse,
    NotificationContentGetResponse,
    NotificationContentMutationResponse,
    NotificationTemplateVersionListResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTemplates:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Courier) -> None:
        template = client.journeys.templates.create(
            template_id="x",
            channel="email",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "channel"}],
                    "version": "2022-01-01",
                },
                "name": "Welcome email",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Courier) -> None:
        template = client.journeys.templates.create(
            template_id="x",
            channel="email",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [
                        {
                            "channels": ["string"],
                            "if": "if",
                            "loop": "loop",
                            "ref": "ref",
                            "channel": "email",
                            "elements": [
                                {
                                    "channels": ["string"],
                                    "if": "if",
                                    "loop": "loop",
                                    "ref": "ref",
                                    "align": "left",
                                    "background_color": "background_color",
                                    "border_color": "border_color",
                                    "border_size": "border_size",
                                    "content": "Welcome!",
                                    "elements": [
                                        {
                                            "type": "string",
                                            "alt_text": "alt_text",
                                            "background_color": "background_color",
                                            "bold": True,
                                            "color": "color",
                                            "content": "content",
                                            "disable_tracking": True,
                                            "font_size": "font_size",
                                            "highlight": "highlight",
                                            "href": "href",
                                            "italic": True,
                                            "src": "src",
                                            "strikethrough": True,
                                            "underline": True,
                                            "width": "width",
                                        }
                                    ],
                                    "font_size": "font_size",
                                    "format": "markdown",
                                    "line_height": "line_height",
                                    "locales": {
                                        "foo": {
                                            "content": "content",
                                            "elements": [{"foo": "bar"}],
                                            "href": "href",
                                            "raw": {"foo": "bar"},
                                            "src": "src",
                                            "title": "title",
                                        }
                                    },
                                    "padding": "padding",
                                    "text_style": "text",
                                    "type": "text",
                                }
                            ],
                            "font_family": "font_family",
                            "font_size": "font_size",
                            "line_height": "line_height",
                            "locales": {
                                "foo": {
                                    "content": "content",
                                    "elements": [{"foo": "bar"}],
                                    "href": "href",
                                    "raw": {"foo": "bar"},
                                    "src": "src",
                                    "title": "title",
                                }
                            },
                            "padding": "padding",
                            "raw": {"foo": "bar"},
                            "type": "channel",
                        }
                    ],
                    "version": "2022-01-01",
                },
                "name": "Welcome email",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
            provider_key="x",
            state="state",
            idempotency_key="order-ORD-456-user-123",
            x_idempotency_expiration="604800",
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Courier) -> None:
        response = client.journeys.templates.with_raw_response.create(
            template_id="x",
            channel="email",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "channel"}],
                    "version": "2022-01-01",
                },
                "name": "Welcome email",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = response.parse()
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Courier) -> None:
        with client.journeys.templates.with_streaming_response.create(
            template_id="x",
            channel="email",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "channel"}],
                    "version": "2022-01-01",
                },
                "name": "Welcome email",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = response.parse()
            assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Courier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            client.journeys.templates.with_raw_response.create(
                template_id="",
                channel="email",
                notification={
                    "brand": {"id": "id"},
                    "content": {
                        "elements": [{"type": "channel"}],
                        "version": "2022-01-01",
                    },
                    "name": "Welcome email",
                    "subscription": {"topic_id": "topic_id"},
                    "tags": ["string"],
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Courier) -> None:
        template = client.journeys.templates.retrieve(
            notification_id="x",
            template_id="x",
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Courier) -> None:
        template = client.journeys.templates.retrieve(
            notification_id="x",
            template_id="x",
            version="version",
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Courier) -> None:
        response = client.journeys.templates.with_raw_response.retrieve(
            notification_id="x",
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = response.parse()
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Courier) -> None:
        with client.journeys.templates.with_streaming_response.retrieve(
            notification_id="x",
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = response.parse()
            assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Courier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            client.journeys.templates.with_raw_response.retrieve(
                notification_id="x",
                template_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            client.journeys.templates.with_raw_response.retrieve(
                notification_id="",
                template_id="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Courier) -> None:
        template = client.journeys.templates.list(
            template_id="x",
        )
        assert_matches_type(JourneyTemplateListResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Courier) -> None:
        template = client.journeys.templates.list(
            template_id="x",
            cursor="cursor",
            limit=1,
        )
        assert_matches_type(JourneyTemplateListResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Courier) -> None:
        response = client.journeys.templates.with_raw_response.list(
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = response.parse()
        assert_matches_type(JourneyTemplateListResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Courier) -> None:
        with client.journeys.templates.with_streaming_response.list(
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = response.parse()
            assert_matches_type(JourneyTemplateListResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Courier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            client.journeys.templates.with_raw_response.list(
                template_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_archive(self, client: Courier) -> None:
        template = client.journeys.templates.archive(
            notification_id="x",
            template_id="x",
        )
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_archive(self, client: Courier) -> None:
        response = client.journeys.templates.with_raw_response.archive(
            notification_id="x",
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = response.parse()
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_archive(self, client: Courier) -> None:
        with client.journeys.templates.with_streaming_response.archive(
            notification_id="x",
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = response.parse()
            assert template is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_archive(self, client: Courier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            client.journeys.templates.with_raw_response.archive(
                notification_id="x",
                template_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            client.journeys.templates.with_raw_response.archive(
                notification_id="",
                template_id="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_versions(self, client: Courier) -> None:
        template = client.journeys.templates.list_versions(
            notification_id="x",
            template_id="x",
        )
        assert_matches_type(NotificationTemplateVersionListResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_versions(self, client: Courier) -> None:
        response = client.journeys.templates.with_raw_response.list_versions(
            notification_id="x",
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = response.parse()
        assert_matches_type(NotificationTemplateVersionListResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_versions(self, client: Courier) -> None:
        with client.journeys.templates.with_streaming_response.list_versions(
            notification_id="x",
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = response.parse()
            assert_matches_type(NotificationTemplateVersionListResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list_versions(self, client: Courier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            client.journeys.templates.with_raw_response.list_versions(
                notification_id="x",
                template_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            client.journeys.templates.with_raw_response.list_versions(
                notification_id="",
                template_id="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_publish(self, client: Courier) -> None:
        template = client.journeys.templates.publish(
            notification_id="x",
            template_id="x",
        )
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_publish_with_all_params(self, client: Courier) -> None:
        template = client.journeys.templates.publish(
            notification_id="x",
            template_id="x",
            version="v321669910225",
            idempotency_key="order-ORD-456-user-123",
            x_idempotency_expiration="604800",
        )
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_publish(self, client: Courier) -> None:
        response = client.journeys.templates.with_raw_response.publish(
            notification_id="x",
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = response.parse()
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_publish(self, client: Courier) -> None:
        with client.journeys.templates.with_streaming_response.publish(
            notification_id="x",
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = response.parse()
            assert template is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_publish(self, client: Courier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            client.journeys.templates.with_raw_response.publish(
                notification_id="x",
                template_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            client.journeys.templates.with_raw_response.publish(
                notification_id="",
                template_id="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_put_content(self, client: Courier) -> None:
        template = client.journeys.templates.put_content(
            notification_id="x",
            template_id="x",
            content={
                "elements": [{"type": "channel"}],
                "version": "2022-01-01",
            },
        )
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_put_content_with_all_params(self, client: Courier) -> None:
        template = client.journeys.templates.put_content(
            notification_id="x",
            template_id="x",
            content={
                "elements": [
                    {
                        "channels": ["string"],
                        "if": "if",
                        "loop": "loop",
                        "ref": "ref",
                        "channel": "email",
                        "elements": [
                            {
                                "channels": ["string"],
                                "loop": "loop",
                                "ref": "ref",
                                "title": "Welcome!",
                                "type": "meta",
                            },
                            {
                                "channels": ["string"],
                                "if": "if",
                                "loop": "loop",
                                "ref": "ref",
                                "align": "left",
                                "background_color": "background_color",
                                "border_color": "border_color",
                                "border_size": "border_size",
                                "content": "Hello {{data.name}}.",
                                "elements": [
                                    {
                                        "type": "string",
                                        "alt_text": "alt_text",
                                        "background_color": "background_color",
                                        "bold": True,
                                        "color": "color",
                                        "content": "content",
                                        "disable_tracking": True,
                                        "font_size": "font_size",
                                        "highlight": "highlight",
                                        "href": "href",
                                        "italic": True,
                                        "src": "src",
                                        "strikethrough": True,
                                        "underline": True,
                                        "width": "width",
                                    }
                                ],
                                "font_size": "font_size",
                                "format": "markdown",
                                "line_height": "line_height",
                                "locales": {
                                    "foo": {
                                        "content": "content",
                                        "elements": [{"foo": "bar"}],
                                        "href": "href",
                                        "raw": {"foo": "bar"},
                                        "src": "src",
                                        "title": "title",
                                    }
                                },
                                "padding": "padding",
                                "text_style": "text",
                                "type": "text",
                            },
                        ],
                        "font_family": "font_family",
                        "font_size": "font_size",
                        "line_height": "line_height",
                        "locales": {
                            "foo": {
                                "content": "content",
                                "elements": [{"foo": "bar"}],
                                "href": "href",
                                "raw": {"foo": "bar"},
                                "src": "src",
                                "title": "title",
                            }
                        },
                        "padding": "padding",
                        "raw": {"foo": "bar"},
                        "type": "channel",
                    }
                ],
                "version": "2022-01-01",
            },
            state="DRAFT",
        )
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_put_content(self, client: Courier) -> None:
        response = client.journeys.templates.with_raw_response.put_content(
            notification_id="x",
            template_id="x",
            content={
                "elements": [{"type": "channel"}],
                "version": "2022-01-01",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = response.parse()
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_put_content(self, client: Courier) -> None:
        with client.journeys.templates.with_streaming_response.put_content(
            notification_id="x",
            template_id="x",
            content={
                "elements": [{"type": "channel"}],
                "version": "2022-01-01",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = response.parse()
            assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_put_content(self, client: Courier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            client.journeys.templates.with_raw_response.put_content(
                notification_id="x",
                template_id="",
                content={
                    "elements": [{"type": "channel"}],
                    "version": "2022-01-01",
                },
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            client.journeys.templates.with_raw_response.put_content(
                notification_id="",
                template_id="x",
                content={
                    "elements": [{"type": "channel"}],
                    "version": "2022-01-01",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_put_locale(self, client: Courier) -> None:
        template = client.journeys.templates.put_locale(
            locale_id="x",
            template_id="x",
            notification_id="x",
            elements=[{"id": "elem_1"}, {"id": "elem_2"}],
        )
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_put_locale_with_all_params(self, client: Courier) -> None:
        template = client.journeys.templates.put_locale(
            locale_id="x",
            template_id="x",
            notification_id="x",
            elements=[
                {
                    "id": "elem_1",
                    "content": "Hola {{data.name}}.",
                    "elements": [{"foo": "bar"}],
                    "href": "href",
                    "raw": {"foo": "bar"},
                    "src": "src",
                    "title": "title",
                },
                {
                    "id": "elem_2",
                    "content": "content",
                    "elements": [{"foo": "bar"}],
                    "href": "href",
                    "raw": {"foo": "bar"},
                    "src": "src",
                    "title": "Bienvenido!",
                },
            ],
            state="DRAFT",
        )
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_put_locale(self, client: Courier) -> None:
        response = client.journeys.templates.with_raw_response.put_locale(
            locale_id="x",
            template_id="x",
            notification_id="x",
            elements=[{"id": "elem_1"}, {"id": "elem_2"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = response.parse()
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_put_locale(self, client: Courier) -> None:
        with client.journeys.templates.with_streaming_response.put_locale(
            locale_id="x",
            template_id="x",
            notification_id="x",
            elements=[{"id": "elem_1"}, {"id": "elem_2"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = response.parse()
            assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_put_locale(self, client: Courier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            client.journeys.templates.with_raw_response.put_locale(
                locale_id="x",
                template_id="",
                notification_id="x",
                elements=[{"id": "elem_1"}, {"id": "elem_2"}],
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            client.journeys.templates.with_raw_response.put_locale(
                locale_id="x",
                template_id="x",
                notification_id="",
                elements=[{"id": "elem_1"}, {"id": "elem_2"}],
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_id` but received ''"):
            client.journeys.templates.with_raw_response.put_locale(
                locale_id="",
                template_id="x",
                notification_id="x",
                elements=[{"id": "elem_1"}, {"id": "elem_2"}],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_replace(self, client: Courier) -> None:
        template = client.journeys.templates.replace(
            notification_id="x",
            template_id="x",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "text"}],
                    "version": "2022-01-01",
                },
                "name": "name",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_replace_with_all_params(self, client: Courier) -> None:
        template = client.journeys.templates.replace(
            notification_id="x",
            template_id="x",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [
                        {
                            "channels": ["string"],
                            "if": "if",
                            "loop": "loop",
                            "ref": "ref",
                            "align": "left",
                            "background_color": "background_color",
                            "border_color": "border_color",
                            "border_size": "border_size",
                            "content": "content",
                            "elements": [
                                {
                                    "type": "string",
                                    "alt_text": "alt_text",
                                    "background_color": "background_color",
                                    "bold": True,
                                    "color": "color",
                                    "content": "content",
                                    "disable_tracking": True,
                                    "font_size": "font_size",
                                    "highlight": "highlight",
                                    "href": "href",
                                    "italic": True,
                                    "src": "src",
                                    "strikethrough": True,
                                    "underline": True,
                                    "width": "width",
                                }
                            ],
                            "font_size": "font_size",
                            "format": "markdown",
                            "line_height": "line_height",
                            "locales": {
                                "foo": {
                                    "content": "content",
                                    "elements": [{"foo": "bar"}],
                                    "href": "href",
                                    "raw": {"foo": "bar"},
                                    "src": "src",
                                    "title": "title",
                                }
                            },
                            "padding": "padding",
                            "text_style": "text",
                            "type": "text",
                        }
                    ],
                    "version": "2022-01-01",
                },
                "name": "name",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
            state="state",
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_replace(self, client: Courier) -> None:
        response = client.journeys.templates.with_raw_response.replace(
            notification_id="x",
            template_id="x",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "text"}],
                    "version": "2022-01-01",
                },
                "name": "name",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = response.parse()
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_replace(self, client: Courier) -> None:
        with client.journeys.templates.with_streaming_response.replace(
            notification_id="x",
            template_id="x",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "text"}],
                    "version": "2022-01-01",
                },
                "name": "name",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = response.parse()
            assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_replace(self, client: Courier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            client.journeys.templates.with_raw_response.replace(
                notification_id="x",
                template_id="",
                notification={
                    "brand": {"id": "id"},
                    "content": {
                        "elements": [{"type": "text"}],
                        "version": "2022-01-01",
                    },
                    "name": "name",
                    "subscription": {"topic_id": "topic_id"},
                    "tags": ["string"],
                },
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            client.journeys.templates.with_raw_response.replace(
                notification_id="",
                template_id="x",
                notification={
                    "brand": {"id": "id"},
                    "content": {
                        "elements": [{"type": "text"}],
                        "version": "2022-01-01",
                    },
                    "name": "name",
                    "subscription": {"topic_id": "topic_id"},
                    "tags": ["string"],
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_content(self, client: Courier) -> None:
        template = client.journeys.templates.retrieve_content(
            notification_id="x",
            template_id="x",
        )
        assert_matches_type(NotificationContentGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_content_with_all_params(self, client: Courier) -> None:
        template = client.journeys.templates.retrieve_content(
            notification_id="x",
            template_id="x",
            version="version",
        )
        assert_matches_type(NotificationContentGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_content(self, client: Courier) -> None:
        response = client.journeys.templates.with_raw_response.retrieve_content(
            notification_id="x",
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = response.parse()
        assert_matches_type(NotificationContentGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_content(self, client: Courier) -> None:
        with client.journeys.templates.with_streaming_response.retrieve_content(
            notification_id="x",
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = response.parse()
            assert_matches_type(NotificationContentGetResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_content(self, client: Courier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            client.journeys.templates.with_raw_response.retrieve_content(
                notification_id="x",
                template_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            client.journeys.templates.with_raw_response.retrieve_content(
                notification_id="",
                template_id="x",
            )


class TestAsyncTemplates:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.create(
            template_id="x",
            channel="email",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "channel"}],
                    "version": "2022-01-01",
                },
                "name": "Welcome email",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.create(
            template_id="x",
            channel="email",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [
                        {
                            "channels": ["string"],
                            "if": "if",
                            "loop": "loop",
                            "ref": "ref",
                            "channel": "email",
                            "elements": [
                                {
                                    "channels": ["string"],
                                    "if": "if",
                                    "loop": "loop",
                                    "ref": "ref",
                                    "align": "left",
                                    "background_color": "background_color",
                                    "border_color": "border_color",
                                    "border_size": "border_size",
                                    "content": "Welcome!",
                                    "elements": [
                                        {
                                            "type": "string",
                                            "alt_text": "alt_text",
                                            "background_color": "background_color",
                                            "bold": True,
                                            "color": "color",
                                            "content": "content",
                                            "disable_tracking": True,
                                            "font_size": "font_size",
                                            "highlight": "highlight",
                                            "href": "href",
                                            "italic": True,
                                            "src": "src",
                                            "strikethrough": True,
                                            "underline": True,
                                            "width": "width",
                                        }
                                    ],
                                    "font_size": "font_size",
                                    "format": "markdown",
                                    "line_height": "line_height",
                                    "locales": {
                                        "foo": {
                                            "content": "content",
                                            "elements": [{"foo": "bar"}],
                                            "href": "href",
                                            "raw": {"foo": "bar"},
                                            "src": "src",
                                            "title": "title",
                                        }
                                    },
                                    "padding": "padding",
                                    "text_style": "text",
                                    "type": "text",
                                }
                            ],
                            "font_family": "font_family",
                            "font_size": "font_size",
                            "line_height": "line_height",
                            "locales": {
                                "foo": {
                                    "content": "content",
                                    "elements": [{"foo": "bar"}],
                                    "href": "href",
                                    "raw": {"foo": "bar"},
                                    "src": "src",
                                    "title": "title",
                                }
                            },
                            "padding": "padding",
                            "raw": {"foo": "bar"},
                            "type": "channel",
                        }
                    ],
                    "version": "2022-01-01",
                },
                "name": "Welcome email",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
            provider_key="x",
            state="state",
            idempotency_key="order-ORD-456-user-123",
            x_idempotency_expiration="604800",
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncCourier) -> None:
        response = await async_client.journeys.templates.with_raw_response.create(
            template_id="x",
            channel="email",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "channel"}],
                    "version": "2022-01-01",
                },
                "name": "Welcome email",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = await response.parse()
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncCourier) -> None:
        async with async_client.journeys.templates.with_streaming_response.create(
            template_id="x",
            channel="email",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "channel"}],
                    "version": "2022-01-01",
                },
                "name": "Welcome email",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = await response.parse()
            assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncCourier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.create(
                template_id="",
                channel="email",
                notification={
                    "brand": {"id": "id"},
                    "content": {
                        "elements": [{"type": "channel"}],
                        "version": "2022-01-01",
                    },
                    "name": "Welcome email",
                    "subscription": {"topic_id": "topic_id"},
                    "tags": ["string"],
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.retrieve(
            notification_id="x",
            template_id="x",
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.retrieve(
            notification_id="x",
            template_id="x",
            version="version",
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncCourier) -> None:
        response = await async_client.journeys.templates.with_raw_response.retrieve(
            notification_id="x",
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = await response.parse()
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncCourier) -> None:
        async with async_client.journeys.templates.with_streaming_response.retrieve(
            notification_id="x",
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = await response.parse()
            assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncCourier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.retrieve(
                notification_id="x",
                template_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.retrieve(
                notification_id="",
                template_id="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.list(
            template_id="x",
        )
        assert_matches_type(JourneyTemplateListResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.list(
            template_id="x",
            cursor="cursor",
            limit=1,
        )
        assert_matches_type(JourneyTemplateListResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncCourier) -> None:
        response = await async_client.journeys.templates.with_raw_response.list(
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = await response.parse()
        assert_matches_type(JourneyTemplateListResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncCourier) -> None:
        async with async_client.journeys.templates.with_streaming_response.list(
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = await response.parse()
            assert_matches_type(JourneyTemplateListResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncCourier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.list(
                template_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_archive(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.archive(
            notification_id="x",
            template_id="x",
        )
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_archive(self, async_client: AsyncCourier) -> None:
        response = await async_client.journeys.templates.with_raw_response.archive(
            notification_id="x",
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = await response.parse()
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_archive(self, async_client: AsyncCourier) -> None:
        async with async_client.journeys.templates.with_streaming_response.archive(
            notification_id="x",
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = await response.parse()
            assert template is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_archive(self, async_client: AsyncCourier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.archive(
                notification_id="x",
                template_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.archive(
                notification_id="",
                template_id="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_versions(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.list_versions(
            notification_id="x",
            template_id="x",
        )
        assert_matches_type(NotificationTemplateVersionListResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_versions(self, async_client: AsyncCourier) -> None:
        response = await async_client.journeys.templates.with_raw_response.list_versions(
            notification_id="x",
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = await response.parse()
        assert_matches_type(NotificationTemplateVersionListResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_versions(self, async_client: AsyncCourier) -> None:
        async with async_client.journeys.templates.with_streaming_response.list_versions(
            notification_id="x",
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = await response.parse()
            assert_matches_type(NotificationTemplateVersionListResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list_versions(self, async_client: AsyncCourier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.list_versions(
                notification_id="x",
                template_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.list_versions(
                notification_id="",
                template_id="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_publish(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.publish(
            notification_id="x",
            template_id="x",
        )
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_publish_with_all_params(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.publish(
            notification_id="x",
            template_id="x",
            version="v321669910225",
            idempotency_key="order-ORD-456-user-123",
            x_idempotency_expiration="604800",
        )
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_publish(self, async_client: AsyncCourier) -> None:
        response = await async_client.journeys.templates.with_raw_response.publish(
            notification_id="x",
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = await response.parse()
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_publish(self, async_client: AsyncCourier) -> None:
        async with async_client.journeys.templates.with_streaming_response.publish(
            notification_id="x",
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = await response.parse()
            assert template is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_publish(self, async_client: AsyncCourier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.publish(
                notification_id="x",
                template_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.publish(
                notification_id="",
                template_id="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_put_content(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.put_content(
            notification_id="x",
            template_id="x",
            content={
                "elements": [{"type": "channel"}],
                "version": "2022-01-01",
            },
        )
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_put_content_with_all_params(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.put_content(
            notification_id="x",
            template_id="x",
            content={
                "elements": [
                    {
                        "channels": ["string"],
                        "if": "if",
                        "loop": "loop",
                        "ref": "ref",
                        "channel": "email",
                        "elements": [
                            {
                                "channels": ["string"],
                                "loop": "loop",
                                "ref": "ref",
                                "title": "Welcome!",
                                "type": "meta",
                            },
                            {
                                "channels": ["string"],
                                "if": "if",
                                "loop": "loop",
                                "ref": "ref",
                                "align": "left",
                                "background_color": "background_color",
                                "border_color": "border_color",
                                "border_size": "border_size",
                                "content": "Hello {{data.name}}.",
                                "elements": [
                                    {
                                        "type": "string",
                                        "alt_text": "alt_text",
                                        "background_color": "background_color",
                                        "bold": True,
                                        "color": "color",
                                        "content": "content",
                                        "disable_tracking": True,
                                        "font_size": "font_size",
                                        "highlight": "highlight",
                                        "href": "href",
                                        "italic": True,
                                        "src": "src",
                                        "strikethrough": True,
                                        "underline": True,
                                        "width": "width",
                                    }
                                ],
                                "font_size": "font_size",
                                "format": "markdown",
                                "line_height": "line_height",
                                "locales": {
                                    "foo": {
                                        "content": "content",
                                        "elements": [{"foo": "bar"}],
                                        "href": "href",
                                        "raw": {"foo": "bar"},
                                        "src": "src",
                                        "title": "title",
                                    }
                                },
                                "padding": "padding",
                                "text_style": "text",
                                "type": "text",
                            },
                        ],
                        "font_family": "font_family",
                        "font_size": "font_size",
                        "line_height": "line_height",
                        "locales": {
                            "foo": {
                                "content": "content",
                                "elements": [{"foo": "bar"}],
                                "href": "href",
                                "raw": {"foo": "bar"},
                                "src": "src",
                                "title": "title",
                            }
                        },
                        "padding": "padding",
                        "raw": {"foo": "bar"},
                        "type": "channel",
                    }
                ],
                "version": "2022-01-01",
            },
            state="DRAFT",
        )
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_put_content(self, async_client: AsyncCourier) -> None:
        response = await async_client.journeys.templates.with_raw_response.put_content(
            notification_id="x",
            template_id="x",
            content={
                "elements": [{"type": "channel"}],
                "version": "2022-01-01",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = await response.parse()
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_put_content(self, async_client: AsyncCourier) -> None:
        async with async_client.journeys.templates.with_streaming_response.put_content(
            notification_id="x",
            template_id="x",
            content={
                "elements": [{"type": "channel"}],
                "version": "2022-01-01",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = await response.parse()
            assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_put_content(self, async_client: AsyncCourier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.put_content(
                notification_id="x",
                template_id="",
                content={
                    "elements": [{"type": "channel"}],
                    "version": "2022-01-01",
                },
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.put_content(
                notification_id="",
                template_id="x",
                content={
                    "elements": [{"type": "channel"}],
                    "version": "2022-01-01",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_put_locale(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.put_locale(
            locale_id="x",
            template_id="x",
            notification_id="x",
            elements=[{"id": "elem_1"}, {"id": "elem_2"}],
        )
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_put_locale_with_all_params(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.put_locale(
            locale_id="x",
            template_id="x",
            notification_id="x",
            elements=[
                {
                    "id": "elem_1",
                    "content": "Hola {{data.name}}.",
                    "elements": [{"foo": "bar"}],
                    "href": "href",
                    "raw": {"foo": "bar"},
                    "src": "src",
                    "title": "title",
                },
                {
                    "id": "elem_2",
                    "content": "content",
                    "elements": [{"foo": "bar"}],
                    "href": "href",
                    "raw": {"foo": "bar"},
                    "src": "src",
                    "title": "Bienvenido!",
                },
            ],
            state="DRAFT",
        )
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_put_locale(self, async_client: AsyncCourier) -> None:
        response = await async_client.journeys.templates.with_raw_response.put_locale(
            locale_id="x",
            template_id="x",
            notification_id="x",
            elements=[{"id": "elem_1"}, {"id": "elem_2"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = await response.parse()
        assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_put_locale(self, async_client: AsyncCourier) -> None:
        async with async_client.journeys.templates.with_streaming_response.put_locale(
            locale_id="x",
            template_id="x",
            notification_id="x",
            elements=[{"id": "elem_1"}, {"id": "elem_2"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = await response.parse()
            assert_matches_type(NotificationContentMutationResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_put_locale(self, async_client: AsyncCourier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.put_locale(
                locale_id="x",
                template_id="",
                notification_id="x",
                elements=[{"id": "elem_1"}, {"id": "elem_2"}],
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.put_locale(
                locale_id="x",
                template_id="x",
                notification_id="",
                elements=[{"id": "elem_1"}, {"id": "elem_2"}],
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.put_locale(
                locale_id="",
                template_id="x",
                notification_id="x",
                elements=[{"id": "elem_1"}, {"id": "elem_2"}],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_replace(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.replace(
            notification_id="x",
            template_id="x",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "text"}],
                    "version": "2022-01-01",
                },
                "name": "name",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_replace_with_all_params(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.replace(
            notification_id="x",
            template_id="x",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [
                        {
                            "channels": ["string"],
                            "if": "if",
                            "loop": "loop",
                            "ref": "ref",
                            "align": "left",
                            "background_color": "background_color",
                            "border_color": "border_color",
                            "border_size": "border_size",
                            "content": "content",
                            "elements": [
                                {
                                    "type": "string",
                                    "alt_text": "alt_text",
                                    "background_color": "background_color",
                                    "bold": True,
                                    "color": "color",
                                    "content": "content",
                                    "disable_tracking": True,
                                    "font_size": "font_size",
                                    "highlight": "highlight",
                                    "href": "href",
                                    "italic": True,
                                    "src": "src",
                                    "strikethrough": True,
                                    "underline": True,
                                    "width": "width",
                                }
                            ],
                            "font_size": "font_size",
                            "format": "markdown",
                            "line_height": "line_height",
                            "locales": {
                                "foo": {
                                    "content": "content",
                                    "elements": [{"foo": "bar"}],
                                    "href": "href",
                                    "raw": {"foo": "bar"},
                                    "src": "src",
                                    "title": "title",
                                }
                            },
                            "padding": "padding",
                            "text_style": "text",
                            "type": "text",
                        }
                    ],
                    "version": "2022-01-01",
                },
                "name": "name",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
            state="state",
        )
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_replace(self, async_client: AsyncCourier) -> None:
        response = await async_client.journeys.templates.with_raw_response.replace(
            notification_id="x",
            template_id="x",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "text"}],
                    "version": "2022-01-01",
                },
                "name": "name",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = await response.parse()
        assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_replace(self, async_client: AsyncCourier) -> None:
        async with async_client.journeys.templates.with_streaming_response.replace(
            notification_id="x",
            template_id="x",
            notification={
                "brand": {"id": "id"},
                "content": {
                    "elements": [{"type": "text"}],
                    "version": "2022-01-01",
                },
                "name": "name",
                "subscription": {"topic_id": "topic_id"},
                "tags": ["string"],
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = await response.parse()
            assert_matches_type(JourneyTemplateGetResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_replace(self, async_client: AsyncCourier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.replace(
                notification_id="x",
                template_id="",
                notification={
                    "brand": {"id": "id"},
                    "content": {
                        "elements": [{"type": "text"}],
                        "version": "2022-01-01",
                    },
                    "name": "name",
                    "subscription": {"topic_id": "topic_id"},
                    "tags": ["string"],
                },
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.replace(
                notification_id="",
                template_id="x",
                notification={
                    "brand": {"id": "id"},
                    "content": {
                        "elements": [{"type": "text"}],
                        "version": "2022-01-01",
                    },
                    "name": "name",
                    "subscription": {"topic_id": "topic_id"},
                    "tags": ["string"],
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_content(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.retrieve_content(
            notification_id="x",
            template_id="x",
        )
        assert_matches_type(NotificationContentGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_content_with_all_params(self, async_client: AsyncCourier) -> None:
        template = await async_client.journeys.templates.retrieve_content(
            notification_id="x",
            template_id="x",
            version="version",
        )
        assert_matches_type(NotificationContentGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_content(self, async_client: AsyncCourier) -> None:
        response = await async_client.journeys.templates.with_raw_response.retrieve_content(
            notification_id="x",
            template_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        template = await response.parse()
        assert_matches_type(NotificationContentGetResponse, template, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_content(self, async_client: AsyncCourier) -> None:
        async with async_client.journeys.templates.with_streaming_response.retrieve_content(
            notification_id="x",
            template_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            template = await response.parse()
            assert_matches_type(NotificationContentGetResponse, template, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_content(self, async_client: AsyncCourier) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `template_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.retrieve_content(
                notification_id="x",
                template_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `notification_id` but received ''"):
            await async_client.journeys.templates.with_raw_response.retrieve_content(
                notification_id="",
                template_id="x",
            )
