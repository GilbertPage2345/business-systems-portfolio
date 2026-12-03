import streamlit as st
from analytics import audit, metrics
import pandas as pd
import sqlite3
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="AssetTrack Analytics", page_icon="📊", layout="wide")
ROOT = Path(__file__).parent
DATA_PATH = ROOT / "data" / "inventory_records.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)
    data["description"] = data["description"].fillna("")
    return data

def query_data(sql, params=()):
    data = load_data()
    with sqlite3.connect(":memory:") as conn:
        data.to_sql("inventory_records", conn, index=False, if_exists="replace")
        return pd.read_sql_query(sql, conn, params=params)

data = audit(load_data())
total = len(data)
missing = int((data["description"].str.strip() == "").sum())
duplicates = int(data["duplicate_label"].sum())
complete = total - missing
accuracy = (complete / total * 100) if total else 0
open_issues = int(data["resolution_status"].isin(["Open", "In progress"]).sum())
# Scenario estimate only: $26 per relabeling event, an illustrative assumption.
unit_cost = st.sidebar.number_input("Assumed cost per missing description ($)", min_value=0.0, value=26.0)
potential_cost = missing * unit_cost

st.title("📊 AssetTrack Analytics")
st.caption("Employee Inventory & Data Integrity Management | DEMO — fictional, synthetic data")
st.info("This portfolio project uses simulated records. It is not affiliated with or based on identifiable employee data from any employer.")

pages = ["Executive Dashboard", "Inventory Explorer", "Data Quality", "SQL Insights", "Automated Triage", "Scenario Planner", "Methodology"]
page = st.sidebar.radio("Navigate", pages)
st.sidebar.markdown("---")
st.sidebar.caption("Dataset: 200 synthetic records · 100 synthetic employees")

if page == "Executive Dashboard":
    st.subheader("Operational overview")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Inventory records", f"{total:,}")
    c2.metric("Description completeness", f"{accuracy:.1f}%", f"{complete:,} complete")
    c3.metric("Records requiring review", f"{open_issues:,}")
    c4.metric("Illustrative cost exposure", f"${potential_cost:,.0f}", help="Uses the adjustable unit cost; illustrative, not an audited saving.")
    left,right = st.columns(2)
    with left:
        status_counts = data["resolution_status"].value_counts().rename_axis("Resolution status").reset_index(name="Records")
        st.plotly_chart(px.bar(status_counts, x="Resolution status", y="Records", title="Issue resolution status"), use_container_width=True)
    with right:
        cat = data.groupby("category", dropna=False).size().reset_index(name="Records").sort_values("Records", ascending=False)
        st.plotly_chart(px.pie(cat, names="category", values="Records", hole=.45, title="Inventory mix"), use_container_width=True)
    st.markdown("#### Management observations")
    st.markdown(
        f"- **{missing} records** have a missing description and should be prioritized for reconciliation.\n"
        f"- **{duplicates} rows** are associated with repeated physical labels and warrant a duplicate-label review.\n"
        f"- **{open_issues} issues** remain open or in progress in this synthetic dataset.\n"
        "- A reliable process should reconcile uploaded records against physical labels before records are marked verified."
    )

elif page == "Inventory Explorer":
    st.subheader("Inventory records")
    col1,col2,col3 = st.columns(3)
    search = col1.text_input("Search employee, record, or item")
    status_filter = col2.multiselect("Resolution status", sorted(data["resolution_status"].unique()), default=sorted(data["resolution_status"].unique()))
    category_filter = col3.multiselect("Category", sorted(data["category"].unique()))
    view = data[data["resolution_status"].isin(status_filter)]
    if category_filter:
        view = view[view["category"].isin(category_filter)]
    if search:
        mask = view.astype(str).apply(lambda col: col.str.contains(search, case=False, na=False, regex=False)).any(axis=1)
        view = view[mask]
    st.caption(f"Showing {len(view)} of {total} records")
    st.dataframe(view, use_container_width=True, hide_index=True)
    st.download_button("Download filtered CSV", view.to_csv(index=False).encode("utf-8"), "assettrack_filtered_records.csv", "text/csv")

elif page == "Data Quality":
    st.subheader("Data quality assessment")
    q = query_data("""
        SELECT category,
               COUNT(*) AS total_records,
               SUM(CASE WHEN TRIM(description) = '' THEN 1 ELSE 0 END) AS missing_descriptions,
               ROUND(100.0 * SUM(CASE WHEN TRIM(description) <> '' THEN 1 ELSE 0 END) / COUNT(*), 1) AS completeness_pct
        FROM inventory_records
        GROUP BY category
        ORDER BY completeness_pct ASC
    """)
    st.dataframe(q, use_container_width=True, hide_index=True)
    st.plotly_chart(px.bar(q, x="category", y="completeness_pct", range_y=[0,100],
                           title="Description completeness by inventory category",
                           labels={"category":"Category","completeness_pct":"Completeness (%)"}),
                    use_container_width=True)
    missing_rows = data[data["description"].str.strip() == ""]
    st.markdown("#### Records requiring description remediation")
    st.dataframe(missing_rows[["record_id","employee_id","employee_name","item_code","category","physical_label","resolution_status"]],
                 use_container_width=True, hide_index=True)

elif page == "SQL Insights":
    st.subheader("SQL-powered analysis")
    st.write("These insights are generated by running SQL queries against an in-memory SQLite database.")
    queries = {
        "Missing descriptions": """SELECT COUNT(*) AS missing_description_records FROM inventory_records WHERE TRIM(description) = '';""",
        "Resolution backlog": """SELECT resolution_status, COUNT(*) AS record_count FROM inventory_records GROUP BY resolution_status ORDER BY record_count DESC;""",
        "Completeness by category": """SELECT category, COUNT(*) AS total_records, SUM(CASE WHEN TRIM(description) = '' THEN 1 ELSE 0 END) AS missing_records, ROUND(100.0 * SUM(CASE WHEN TRIM(description) <> '' THEN 1 ELSE 0 END) / COUNT(*),1) AS completeness_pct FROM inventory_records GROUP BY category ORDER BY completeness_pct;""",
        "Potential duplicate physical labels": """SELECT physical_label, COUNT(*) AS occurrences FROM inventory_records GROUP BY physical_label HAVING COUNT(*) > 1 ORDER BY occurrences DESC;"""
    }
    choice = st.selectbox("Choose a query", list(queries.keys()))
    st.code(queries[choice], language="sql")
    if choice == "Missing descriptions":
        result = query_data(queries[choice])
    else:
        result = query_data(queries[choice])
    st.dataframe(result, use_container_width=True, hide_index=True)
    st.download_button("Download query results", result.to_csv(index=False).encode("utf-8"), "assettrack_sql_results.csv", "text/csv")

elif page == "Automated Triage":
    st.subheader("Explainable exception triage")
    st.caption("Rules-based decision support, not a trained AI model. All corrections require human verification.")
    queue = data[data.issue].copy()
    queue["rank"] = queue.priority.map({"High": 0, "Medium": 1})
    queue = queue.sort_values(["rank", "record_id"])
    priority = st.multiselect("Priority", ["High", "Medium"], default=["High", "Medium"])
    queue = queue[queue.priority.isin(priority)]
    st.metric("Flagged records in view", len(queue))
    st.dataframe(queue[["record_id", "physical_label", "priority", "missing_description", "missing_label", "duplicate_label", "label_mismatch", "recommended_action"]], hide_index=True, use_container_width=True)
    st.download_button("Export remediation queue", queue.drop(columns="rank").to_csv(index=False), "remediation_queue.csv", "text/csv")

elif page == "Scenario Planner":
    st.subheader("Remediation scenario planner")
    st.caption("Hypothetical outcomes, not observed historical results.")
    resolved = st.slider("Missing descriptions to resolve", 0, missing, missing//2)
    c1,c2,c3 = st.columns(3)
    c1.metric("Remaining missing descriptions", missing-resolved)
    c2.metric("Projected completeness", f"{100*(complete+resolved)/total:.1f}%" if total else "0%")
    c3.metric("Remaining illustrative exposure", f"${(missing-resolved)*unit_cost:,.2f}")
    scenario = pd.DataFrame({"Stage":["Baseline", "Projected"], "Missing descriptions":[missing, missing-resolved]})
    st.plotly_chart(px.bar(scenario, x="Stage", y="Missing descriptions", text_auto=True), use_container_width=True)

else:
    st.subheader("Methodology & assumptions")
    st.markdown("""
    **Business question:** How can an organization identify and remediate incomplete employee inventory records while reducing the risk of repeat data-quality failures?

    **Dataset:** 200 synthetic inventory records assigned to 100 fictional employees. The sample intentionally includes missing descriptions and repeated physical labels so that data-quality checks can be demonstrated.

    **Metric definitions**
    - Description completeness = records with a non-empty description ÷ total records.
    - Missing description count = records where description is blank or null.
    - Duplicate-label review = physical labels appearing on more than one record.
    - Open backlog = records with an Open or In progress resolution status.
    - Illustrative cost exposure = missing-description count × adjustable relabeling cost (default $26).

    **Important:** The $26 unit cost is a modeling assumption for demonstration. The displayed amount is potential cost exposure, not verified savings or a historical employer result. In a real deployment, the unit cost and metric definitions would be validated with Finance and Operations stakeholders.

    **Recommended controls**
    1. Require a description and physical label before upload completion.
    2. Run duplicate-label and missing-field checks during ingestion.
    3. Assign each exception an owner, status, and due date.
    4. Reconcile digital records against physical labels during periodic audits.
    5. Track completeness and backlog trends over time.
    """)
    st.markdown("**Next enhancements:** user authentication, editable issue workflow, historical trend data, role-based access, and connection to a production database.")
