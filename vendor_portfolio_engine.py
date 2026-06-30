# Vendor Portfolio Analytics Engine
# Analyze and optimize vendor portfolio across services, SaaS, and managed providers

import pandas as pd
from datetime import datetime

class VendorPortfolioEngine:
    def __init__(self):
        self.vendor_categories = {
            'professional_services': 15,
            'saas_subscriptions': 15,
            'managed_services': 15
        }
        self.consolidation_target = 30  # Target 30 total vendors (from 45+)
    
    def load_vendor_data(self, filepath):
        '''Load FY2023 vendor cost data'''
        df = pd.read_excel(filepath)
        return df
    
    def analyze_vendor_spend(self, vendor_data):
        '''Analyze spend by vendor and category'''
        spend_analysis = {}
        
        for vendor in vendor_data['Professional Services'].unique():
            vendor_records = vendor_data[vendor_data['Professional Services'] == vendor]
            spend_analysis[vendor] = {
                'category': 'Professional Services',
                'total_opex': vendor_records['** Dept Summary** With Total FY2023 Opex'].sum(),
                'record_count': len(vendor_records),
                'avg_cost': vendor_records['Operational Cost Breakdown'].mean()
            }
        
        return spend_analysis
    
    def identify_consolidation_opportunities(self, vendor_data):
        '''Identify vendors for consolidation'''
        opportunities = []
        
        # Analyze overlaps in categories
        saas_vendors = vendor_data['Software Subscriptions'].unique()
        
        # Group by functionality
        collaboration_tools = [v for v in saas_vendors if 'salesforce' in v.lower() or 'service' in v.lower()]
        
        if len(collaboration_tools) > 1:
            opportunity = {
                'category': 'SaaS Consolidation',
                'vendors': collaboration_tools,
                'potential_savings': 'Consolidate to single platform',
                'savings_pct': 0.15
            }
            opportunities.append(opportunity)
        
        return opportunities
    
    def vendor_rationalization_roadmap(self, vendor_data):
        '''Create vendor rationalization roadmap'''
        roadmap = {
            'phase_1': {
                'timeline': 'Q1 2024',
                'target_vendors': 40,
                'actions': ['Audit all vendor contracts', 'Identify duplicates', 'Gap analysis'],
                'savings_pct': 0.05
            },
            'phase_2': {
                'timeline': 'Q2 2024',
                'target_vendors': 35,
                'actions': ['Renegotiate contracts', 'Consolidate SaaS', 'Migrate workloads'],
                'savings_pct': 0.08
            },
            'phase_3': {
                'timeline': 'Q3-Q4 2024',
                'target_vendors': 30,
                'actions': ['Complete migrations', 'Close redundant contracts', 'Optimize SLAs'],
                'savings_pct': 0.15
            }
        }
        return roadmap
    
    def vendor_performance_scorecard(self, vendor_data):
        '''Create vendor performance scorecard'''
        scorecard = {}
        
        managed_services = vendor_data['Managed Services,'].unique()
        for vendor in managed_services:
            vendor_records = vendor_data[vendor_data['Managed Services,'] == vendor]
            
            performance = {
                'vendor': vendor,
                'total_spend': int(vendor_records['** Dept Summary** With Total FY2023 Opex'].sum()),
                'service_count': len(vendor_records),
                'avg_cost_per_service': int(vendor_records['Operational Cost Breakdown'].mean()),
                'performance_rating': 'TBD'  # To be determined from SLAs
            }
            scorecard[vendor] = performance
        
        return scorecard

if __name__ == "__main__":
    engine = VendorPortfolioEngine()
    print("Vendor Portfolio Engine v1.0 initialized")
    print("Vendors: 45+ | Target consolidation: 30 | Savings goal: 15-18%")
