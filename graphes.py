

PALETTE = [
    "#5470C6", "#91CC75", "#FAC858", "#EE6666", "#73C0DE",
    "#3BA272", "#FC8452", "#9A60B4", "#EA7CCC",
]



def line_option(x, y, title="", xlabel="", ylabel=""):
    return {
        "title": {"text": title} if title else {},
        "tooltip": {"trigger": "axis"},
        "grid": {"left": "8%", "right": "5%", "bottom": "12%", "containLabel": True},
        "xAxis": {
            "type": "category",
            "name": xlabel,
            "nameLocation": "middle",
            "nameGap": 30,
            "data": x,
        },
        "yAxis": {
            "type": "value",
            "name": ylabel,
            "nameLocation": "middle",
            "nameGap": 40,
        },
        "series": [
            {
                "data": y,
                "type": "line",
                "smooth": True,
                "symbol": "circle",
                "symbolSize": 6,
                "areaStyle": {"opacity": 0.1},
                "itemStyle": {"color": PALETTE[0]},
            }
        ],
    }


#
def pie_option(labels, values, title=""):
    data = [{"name": str(l), "value": v} for l, v in zip(labels, values)]
    return {
        "title": {"text": title} if title else {},
        "tooltip": {"trigger": "item", "formatter": "{b}: {c} ({d}%)"},
        "legend": {"orient": "horizontal", "bottom": 0, "type": "scroll"},
        "color": PALETTE,
        "series": [
            {
                "type": "pie",
                "radius": ["35%", "65%"],
                "center": ["50%", "48%"],
                "avoidLabelOverlap": True,
                "itemStyle": {
                    "borderRadius": 4,
                    "borderColor": "#fff",
                    "borderWidth": 2,
                },
                "label": {"formatter": "{b}\n{d}%"},
                "data": data,
            }
        ],
    }



def bar_option(labels, values, title="", xlabel="", ylabel="", horizontal=False):
    labels = [str(l) for l in labels]

    category_axis = {
        "type": "category",
        "data": labels,
        "name": ylabel if horizontal else xlabel,
        "nameLocation": "middle",
        "nameGap": 60 if horizontal else 30,
    }
    value_axis = {
        "type": "value",
        "name": xlabel if horizontal else ylabel,
        "nameLocation": "middle",
        "nameGap": 40,
    }

    option = {
        "title": {"text": title} if title else {},
        "tooltip": {"trigger": "axis", "axisPointer": {"type": "shadow"}},
        "grid": {
            "left": "3%",
            "right": "8%",
            "bottom": "12%",
            "top": "10%",
            "containLabel": True,
        },
        "series": [
            {
                "data": values,
                "type": "bar",
                "barMaxWidth": 40,
                "itemStyle": {"color": PALETTE[0], "borderRadius": [4, 4, 4, 4]},
                "label": {"show": True, "position": "right" if horizontal else "top"},
            }
        ],
    }

    if horizontal:
        option["xAxis"] = value_axis
        option["yAxis"] = category_axis
    else:
        option["xAxis"] = category_axis
        option["yAxis"] = value_axis

    return option


def grouped_bar_option(categories, series, title="", xlabel="", ylabel="", horizontal=False, stack=False):
    categories = [str(c) for c in categories]

    category_axis = {
        "type": "category",
        "data": categories,
        "name": ylabel if horizontal else xlabel,
        "nameLocation": "middle",
        "nameGap": 70 if horizontal else 30,
    }
    value_axis = {
        "type": "value",
        "name": xlabel if horizontal else ylabel,
        "nameLocation": "middle",
        "nameGap": 40,
    }

    series_list = []
    for i, (name, values) in enumerate(series.items()):
        s = {
            "name": str(name),
            "type": "bar",
            "data": values,
            "itemStyle": {"color": PALETTE[i % len(PALETTE)]},
        }
        if stack:
            s["stack"] = "total"
            s["label"] = {"show": True, "position": "inside", "formatter": "{c}%"}
        series_list.append(s)

    option = {
        "title": {"text": title} if title else {},
        "tooltip": {"trigger": "axis", "axisPointer": {"type": "shadow"}},
        "legend": {"bottom": 0, "type": "scroll"},
        "grid": {
            "left": "3%",
            "right": "8%",
            "bottom": "15%",
            "top": "10%",
            "containLabel": True,
        },
        "series": series_list,
    }

    if horizontal:
        option["xAxis"] = value_axis
        option["yAxis"] = category_axis
    else:
        option["xAxis"] = category_axis
        option["yAxis"] = value_axis

    return option