from AGENTS import market_agent, product_agent, growth_agent, finance_agent, founder_review_agent
def run(ctx): return [a.run(ctx) for a in [market_agent,product_agent,growth_agent,finance_agent,founder_review_agent]]
