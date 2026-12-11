# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .locales import Locales
from .alignment import Alignment
from .elemental_base_node import ElementalBaseNode

__all__ = ["ElementalActionNode"]


class ElementalActionNode(ElementalBaseNode):
    """Allows the user to execute an action. Can be a button or a link."""

    content: str
    """The text content of the action shown to the user.

    Supports Handlebars. How a variable resolves depends on the content's `scope`.
    Under `strict`, which every notification template uses, write `{{data.name}}`,
    `{{profile.email}}`, `{{tenant.name}}`, or `{{$.item.name}}` inside a `loop`,
    because a bare `{{name}}` renders as an empty string. Under `default`, which
    inline `message.content` and tenant templates use when `scope` is left out,
    `{{name}}` reads the send's `data` and `{{data.name}}` renders as an empty
    string. Block helpers such as `{{#if ...}}` and partials work under both.
    """

    href: str
    """The target URL of the action.

    Supports Handlebars, resolved the same way as `content`.
    """

    action_id: Optional[str] = None
    """A unique id used to identify the action when it is executed."""

    align: Optional[Alignment] = None
    """The alignment of the action button. Defaults to "center"."""

    background_color: Optional[str] = None
    """The background color of the action button."""

    border_radius: Optional[str] = None
    """CSS border-radius applied to the action button. For example, `4px`"""

    border_size: Optional[str] = None
    """CSS border width applied to the action button. For example, `1px`"""

    disable_tracking: Optional[bool] = None
    """
    When true, the action's href is not rewritten for click-through tracking, even
    when click-through tracking is enabled for the workspace.
    """

    font_size: Optional[str] = None
    """CSS font-size applied to the action button label. For example, `14px`"""

    locales: Optional[Locales] = None
    """Region specific content.

    See
    [locales docs](https://www.courier.com/docs/platform/content/elemental/locales/)
    for more details.
    """

    padding: Optional[str] = None
    """CSS padding applied to the action button. For example, `8px 16px`"""

    style: Optional[Literal["button", "secondary", "tertiary", "link"]] = None
    """How prominent the action should be.

    `button` is the default, `secondary` and `tertiary` are the other two button
    styles, and `link` renders as inline text rather than a button.

    Each channel draws these as closely as its medium allows. Email fills `button`,
    outlines `secondary`, and underlines `tertiary`. The in-app Inbox fills
    `button`, outlines `secondary`, and draws `tertiary` as a solid button. Slack
    renders all three as Block Kit buttons, with `secondary` in Slack's `primary`
    style and `tertiary` in its `danger` style.

    `background_color` is the fill for `button`, and the border and label color for
    `secondary`. For `tertiary` it colors the underline and label in email and the
    fill in the Inbox. It does not apply to `link`. An Inbox theme that sets its own
    action colors takes precedence over the template.
    """
