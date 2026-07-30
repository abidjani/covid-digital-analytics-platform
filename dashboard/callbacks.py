import requests

from dash import Input, Output, State, ALL, callback, ctx
from dash.exceptions import PreventUpdate


HIDDEN_STYLE = {
    "display": "none",
    "position": "fixed",
    "top": 0,
    "left": 0,
    "width": "100%",
    "height": "100%",
    "backgroundColor": "rgba(0,0,0,0.6)",
    "justifyContent": "center",
    "alignItems": "center",
    "zIndex": "9999",
}

VISIBLE_STYLE = {
    **HIDDEN_STYLE,
    "display": "flex",
}


@callback(
    Output("comment-modal", "style"),
    Output("selected-chart", "data"),
    Output("comment-name", "value"),
    Output("comment-text", "value"),

    Input({"type": "comment-button", "chart": ALL}, "n_clicks"),
    Input("close-comment", "n_clicks"),
    Input("save-comment", "n_clicks"),

    State({"type": "comment-button", "chart": ALL}, "id"),
    State("comment-name", "value"),
    State("comment-text", "value"),
    State("selected-chart", "data"),

    prevent_initial_call=True,
)
def comment_modal(
    button_clicks,
    close_click,
    save_click,
    button_ids,
    name,
    comment,
    chart,
):

    trigger = ctx.triggered_id

    if trigger is None:
        raise PreventUpdate

    # ----------------------------
    # OPEN POPUP
    # ----------------------------
    if isinstance(trigger, dict):

        if not button_clicks or all(x in (None, 0) for x in button_clicks):
            raise PreventUpdate

        return (
            VISIBLE_STYLE,
            trigger["chart"],
            "",
            "",
        )

    # ----------------------------
    # CLOSE BUTTON
    # ----------------------------
    if trigger == "close-comment":

        return (
            HIDDEN_STYLE,
            None,
            name,
            comment,
        )

    # ----------------------------
    # SAVE BUTTON
    # ----------------------------
    if trigger == "save-comment":

        if not name or not comment:
            return (
                VISIBLE_STYLE,
                chart,
                name,
                comment,
            )

        payload = {
            "chart": chart,
            "author": name,
            "comment": comment,
        }

        try:
            response = requests.post(
                "http://127.0.0.1:8000/comments",
                json=payload,
                timeout=10,
            )

            response.raise_for_status()

            return (
                HIDDEN_STYLE,
                None,
                "",
                "",
            )

        except requests.RequestException:

            return (
                VISIBLE_STYLE,
                chart,
                name,
                comment,
            )

    raise PreventUpdate