# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional

from .locales import Locales
from .elemental_base_node import ElementalBaseNode
from .elemental_node_non_channel import ElementalNodeNonChannel

__all__ = ["ElementalChannelNode"]


class ElementalChannelNode(ElementalBaseNode):
    """
    The channel element allows a notification to be customized based on which channel it is sent through.  For example, you may want to display a detailed message when the notification is sent through email,  and a more concise message in a push notification. Channel elements are only valid as top-level  elements; you cannot nest channel elements. If there is a channel element specified at the top-level  of the document, all sibling elements must be channel elements. Note: As an alternative, most elements support a `channel` property. Which allows you to selectively  display an individual element on a per channel basis. See the  [control flow docs](https://www.courier.com/docs/platform/content/elemental/control-flow/) for more details.
    """

    channel: Optional[str] = None
    """The channel the contents of this element should be applied to.

    Can be `email`, `push`, `direct_message`, `sms` or a provider such as slack
    """

    elements: Optional[List[ElementalNodeNonChannel]] = None
    """An array of elements to apply to the channel.

    If `raw` has not been specified, `elements` is `required`. Channel elements
    cannot nest, so these are any node except another channel block.
    """

    font_family: Optional[str] = None
    """Email only.

    The CSS `font-family` stack for the rendered email, such as
    `Roboto, Arial, sans-serif`. Google Fonts are loaded automatically. Defaults to
    `Helvetica, Arial, sans-serif`.
    """

    font_size: Optional[str] = None
    """Email only.

    Document-level base font size (CSS px, e.g. `16px`) for body content — text,
    quote, list and action button labels. Heading styles (`h1`/`h2`/`h3`) and
    `subtext` keep their preset sizes.
    """

    line_height: Optional[str] = None
    """Email only.

    Document-level line height (CSS px or unitless multiplier, e.g. `24px` or `1.5`)
    applied to all body content unless overridden per block.
    """

    locales: Optional[Locales] = None
    """Region specific content.

    See
    [locales docs](https://www.courier.com/docs/platform/content/elemental/locales/)
    for more details.
    """

    padding: Optional[str] = None
    """Email only.

    Document-level body padding applied once around the email body, as a CSS px
    shorthand (1–4 values), e.g. `48px 64px`.
    """

    raw: Optional[Dict[str, object]] = None
    """Raw data to apply to the channel.

    If `elements` has not been specified, `raw` is required.
    """
