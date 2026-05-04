import pandas as pd
from rapidfuzz import process, fuzz

import pandas as pd
from rapidfuzz import process, fuzz

import pandas as pd
from rapidfuzz import process, fuzz

def run_hierarchical_fuzzy(df, config, match_threshold=70):
    # Mapping the UI 'traceback' selection to our validation layer
    brand_col = config.get('traceback') 
    match_cols = config.get('selected_columns')
    
    # Default to IBV Name if 'All' is selected for clarity
    if match_cols == "All":
        target_col = "IBV Name" if "IBV Name" in df.columns else df.select_dtypes(include=['object']).columns[0]
    else:
        target_col = match_cols[0]
    
    summary_data = []
    
    # Validation Layer: Group by Brand so different brands never mix
    if brand_col and brand_col in df.columns:
        grouped = df.groupby(brand_col)
        
        for brand_identifier, sub_df in grouped:
            unique_vals = sub_df[target_col].dropna().unique().tolist()
            processed = set()

            for val in unique_vals:
                if val in processed:
                    continue
                
                # Fuzzy match ONLY within this specific brand group
                matches = process.extract(val, unique_vals, 
                                          scorer=fuzz.token_sort_ratio, 
                                          score_cutoff=match_threshold)
                
                # Identify variations (items similar to the 'Canonical' name)
                variations = [m[0] for m in matches if str(m[0]).strip() != str(val).strip()]
                
                if variations:
                    # Logic to find all Excel rows for this group
                    all_names = [val] + variations
                    relevant_rows = sub_df[sub_df[target_col].isin(all_names)]
                    
                    # Create the row string (Pandas index + 2 for Excel row)
                    row_list = ", ".join([str(i + 2) for i in relevant_rows.index])
                    codes_list = relevant_rows['IBV Code'].astype(str).tolist()
                    brands_list = relevant_rows['Brand Code'].astype(str).tolist() # <--- Capture Brand Codes
                    summary_data.append({
                        "Column Name": target_col,
                        "Canonical Name": val,
                        "Total Count": len(relevant_rows),
                        "Variations Found": " | ".join(relevant_rows[target_col].astype(str).tolist()),
                        "Excel Row Numbers": row_list,
                        "IBV Codes": " | ".join(codes_list), # <--- New column for exact codes
                        "Brand Codes": " | ".join(brands_list), # <--- Add to summary
                        
                        "Traceback (Brand Code)": brand_identifier
                    })
                    
                    processed.update(all_names)

    return pd.DataFrame(summary_data)

def generate_fuzzy_report(df, config, match_threshold=85):
    final_df = run_hierarchical_fuzzy(df, config, match_threshold)
    output_file = "Fuzzy_Match_Results_Final.xlsx"
    
    # Final column ordering as per your requirement
    columns_order = [
        "Column Name", "Canonical Name", "Total Count", 
        "Variations Found", "IBV Codes","Brand Codes","Excel Row Numbers", "Traceback (Brand Code)"
    ]
    
    if not final_df.empty:
        final_df[columns_order].to_excel(output_file, index=False)
        print(f"🎉 Summary saved to {output_file}")
    else:
        print("No variations found with the current threshold.")
def generate_sweetviz_report(df):
    """
    Placeholder for Sweetviz analysis. 
    If you have sweetviz installed, you can uncomment the lines below.
    """
    try:
        import sweetviz as sv
        print("--- Generating Sweetviz Report ---")
        report = sv.analyze(df)
        report.show_html("Data_Profile_Report.html")
    except ImportError:
        print("Sweetviz library not found. Skipping Sweetviz report.")