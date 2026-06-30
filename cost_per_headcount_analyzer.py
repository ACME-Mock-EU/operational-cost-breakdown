# Cost Per Headcount Analyzer
# Analyze and optimize cost efficiency per employee

import pandas as pd
import numpy as np

class CostPerHeadcountAnalyzer:
    def __init__(self):
        self.best_practice_range = (138000, 200000)  # $138K-$200K ideal
        self.benchmark_avg = 291000  # Current avg from data
    
    def calculate_cost_per_headcount(self, operational_data):
        '''Calculate cost per headcount by department'''
        cost_analysis = {}
        
        for idx, row in operational_data.iterrows():
            department = row.get('Professional Services', 'Unknown')
            total_opex = row['** Dept Summary** With Total FY2023 Opex']
            cost_per_hc = row['**cost Per Headcount** By Department']
            
            efficiency = self._efficiency_score(cost_per_hc)
            
            cost_analysis[department] = {
                'total_opex': int(total_opex),
                'cost_per_headcount': int(cost_per_hc),
                'efficiency_score': efficiency,
                'vs_best_practice': int(cost_per_hc - self.best_practice_range[0]),
                'optimization_needed': cost_per_hc > self.best_practice_range[1]
            }
        
        return cost_analysis
    
    def _efficiency_score(self, cost_per_hc):
        '''Score cost per headcount efficiency (0-100)'''
        if cost_per_hc <= self.best_practice_range[1]:
            score = 100
        elif cost_per_hc <= self.benchmark_avg:
            score = 75 - ((cost_per_hc - self.best_practice_range[1]) / 50000) * 25
        else:
            score = max(10, 75 - ((cost_per_hc - self.benchmark_avg) / 100000) * 65)
        
        return round(max(10, min(100, score)), 1)
    
    def department_benchmarking(self, operational_data):
        '''Benchmark departments against best practice'''
        benchmarks = []
        
        for idx, row in operational_data.iterrows():
            dept_name = row.get('Professional Services', f'Dept {idx}')
            cost_per_hc = row['**cost Per Headcount** By Department']
            
            gap = cost_per_hc - self.best_practice_range[0]
            gap_pct = (gap / self.best_practice_range[0]) * 100
            
            benchmark = {
                'department': dept_name,
                'current_cost_per_hc': int(cost_per_hc),
                'best_practice_min': self.best_practice_range[0],
                'best_practice_max': self.best_practice_range[1],
                'gap_from_best': int(gap),
                'gap_pct': round(gap_pct, 1),
                'status': 'Excellent' if cost_per_hc <= self.best_practice_range[1] else 'Needs Optimization'
            }
            benchmarks.append(benchmark)
        
        return sorted(benchmarks, key=lambda x: x['current_cost_per_hc'])
    
    def optimization_opportunities(self, operational_data):
        '''Identify optimization opportunities'''
        opportunities = []
        
        for idx, row in operational_data.iterrows():
            cost_per_hc = row['**cost Per Headcount** By Department']
            if cost_per_hc > self.best_practice_range[1]:
                gap = cost_per_hc - self.best_practice_range[1]
                savings_pct = (gap / cost_per_hc) * 100
                
                opportunity = {
                    'department': row.get('Professional Services', f'Dept {idx}'),
                    'current_cost_per_hc': int(cost_per_hc),
                    'target_cost_per_hc': self.best_practice_range[1],
                    'gap': int(gap),
                    'savings_pct': round(savings_pct, 1),
                    'total_opex': int(row['** Dept Summary** With Total FY2023 Opex']),
                    'optimization_strategy': self._suggest_strategy(cost_per_hc)
                }
                opportunities.append(opportunity)
        
        return sorted(opportunities, key=lambda x: x['gap'], reverse=True)
    
    def _suggest_strategy(self, cost_per_hc):
        '''Suggest optimization strategy based on cost level'''
        if cost_per_hc > 500000:
            return 'Structural review - consider offshoring or outsourcing'
        elif cost_per_hc > 350000:
            return 'Adjust FTE/contractor mix - increase contractor ratio'
        elif cost_per_hc > 250000:
            return 'Process optimization - streamline workflows'
        else:
            return 'Slight optimization - monitor and maintain'
    
    def variance_analysis(self, operational_data):
        '''Analyze cost per headcount variance'''
        cost_per_hc_values = operational_data['**cost Per Headcount** By Department'].values
        
        variance = {
            'min': int(cost_per_hc_values.min()),
            'max': int(cost_per_hc_values.max()),
            'mean': int(cost_per_hc_values.mean()),
            'std_dev': int(cost_per_hc_values.std()),
            'variance_ratio': round(cost_per_hc_values.max() / cost_per_hc_values.min(), 1),
            'cv': round((cost_per_hc_values.std() / cost_per_hc_values.mean()) * 100, 1)
        }
        
        return variance

if __name__ == "__main__":
    analyzer = CostPerHeadcountAnalyzer()
    print("Cost Per Headcount Analyzer v1.0 initialized")
    print("Best Practice Range: $138K-$200K | Current Avg: $291K")
