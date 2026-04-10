import os
import pandas as pd
import asyncio
from anthropic import AsyncAnthropic
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# BLOCK 1: THE DATA LOADER
# ==========================================
def load_and_prep_data(file_path):
    # Narrate: "Ingesting the CSV and filtering for High Priority/UK records."
    df = pd.read_csv(file_path)
    records = df[(df['priority'] == 'High') & (df['region'] == 'UK')].to_dict('records')
    return records

# ==========================================
# BLOCK 2: THE PROMPT BUILDER
# ==========================================
def build_constructed_prompt(records):
    # Narrate: "I'm building the 'Constructed Prompt' here using XML tags."
    prompt = "Please summarize the following high-priority legal logs into a clear JSON format:\n\n"
    
    for record in records:
        prompt += f"<log_entry id='{record['id']}'>\n"
        prompt += f"Content: {record['body']}\n"
        prompt += f"</log_entry>\n"
        
    return prompt

# ==========================================
# BLOCK 3: THE API CALLER (Inference Block)
# ==========================================
async def get_summary(final_prompt):
    # Initializing the 2026 production client
    client = AsyncAnthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    
    try:
        # Targeting the Claude 4.5 Haiku stable release
        message = await client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            messages=[{"role": "user", "content": final_prompt}]
        )
        return message.content[0].text
    except Exception as e:
        return f"API Connection Error: {e}"

# ==========================================
# THE BRIDGE (THE ORCHESTRATOR)
# ==========================================
async def main():
    try:
        # 1. Block 1 returns 'records'
        records = load_and_prep_data('legal_logs.csv')
        
        # 2. THE HAND-OFF: 
        final_prompt = build_constructed_prompt(records)
        
        # 3. THE FEED: 
        response = await get_summary(final_prompt)
        
        print("\n--- CLAUDE 4.5 HAIKU SUMMARY ---")
        print(response)
        
    except Exception as e:
        print(f"System Orchestration Error: {e}")

# The "Start" Button
if __name__ == "__main__":
    asyncio.run(main())