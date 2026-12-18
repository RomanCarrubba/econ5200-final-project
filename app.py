
import json

import numpy as np
import plotly.graph_objects as go
import streamlit as st

r = json.load(open("results.json"))
st.set_page_config(page_title="Consulting Report", layout="wide")
st.title(r["question"])
st.caption(f"{r['design']}, {r['estimand']}, N = {r['n']:,}")
st.warning("Provisional estimate: a causal interpretation requires parallel trends and accurate policy histories. Some comparison states may have incentives; the interval does not capture this uncertainty.")

st.sidebar.header("Your scenario")
reach = st.sidebar.number_input("Total light-duty vehicles", min_value=1, value=100, step=10)
bias = st.sidebar.slider("Hidden bias you are willing to assume (share of the estimate)", -1.0, 1.0, 0.0, 0.05,
                         help="0 trusts the design. 0.5 assumes half the estimate is confounding.")

est = r["estimate"] * (1 - bias)
se = r["se"]
total = est / 100 * reach
total_lo = (est - 1.96 * se) / 100 * reach
total_hi = (est + 1.96 * se) / 100 * reach

c1, c2 = st.columns(2)
c1.metric("Estimated EV-share change (percentage points)", f"{est:+.3f}")
c2.metric("Conditional change in EVs", f"{total:+,.1f}",
          f"95% CI [{total_lo:+,.1f}, {total_hi:+,.1f}]")

st.markdown(
    f"For **{reach:,}** light-duty vehicles, the estimated counterfactual change is "
    f"**{total:+,.1f} EVs**, assuming {bias:.0%} hidden bias and that the causal assumptions hold."
)
st.caption("Assumes the estimate applies to this state and the vehicle total stays fixed.")

grid = np.linspace(-1, 1, 81)
mid = r["estimate"] * (1 - grid)
fig = go.Figure()
fig.add_trace(go.Scatter(x=grid, y=mid + 1.96 * se, mode="lines", line=dict(width=0), showlegend=False))
fig.add_trace(go.Scatter(x=grid, y=mid - 1.96 * se, mode="lines", line=dict(width=0), fill="tonexty",
                         fillcolor="rgba(46,109,180,0.2)", name="95% CI"))
fig.add_trace(go.Scatter(x=grid, y=mid, mode="lines", line=dict(color="#2E6DB4"), name="Effect per unit"))
fig.add_hline(y=0, line_dash="dot", line_color="grey")
fig.add_vline(x=bias, line_dash="dash", line_color="#b03a2e")
fig.update_layout(xaxis_title="Assumed hidden bias (share of the estimate)", yaxis_title=r["unit"],
                  template="plotly_white")
st.plotly_chart(fig)
