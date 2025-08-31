from dataclasses import dataclass
from decimal import Decimal
from datetime import date
from typing import Optional, List

@dataclass
class Income:
    id: Optional[int]
    date: date
    source: str
    category: str
    description: str
    amount: Decimal
    
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'date': self.date.isoformat(),
            'source': self.source,
            'category': self.category,
            'description': self.description,
            'amount': str(self.amount)
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Income':
        return cls(
            id=data.get('id'),
            date=date.fromisoformat(data['date']),
            source=data['source'],
            category=data['category'],
            description=data.get('description', ''),
            amount=Decimal(data['amount'])
        )

@dataclass
class Expense:
    id: Optional[int]
    date: date
    category: str
    description: str
    amount: Decimal
    
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'date': self.date.isoformat(),
            'category': self.category,
            'description': self.description,
            'amount': str(self.amount)
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Expense':
        return cls(
            id=data.get('id'),
            date=date.fromisoformat(data['date']),
            category=data['category'],
            description=data.get('description', ''),
            amount=Decimal(data['amount'])
        )

@dataclass
class MonthlySummary:
    year: int
    month: int
    total_income: Decimal
    total_expense: Decimal
    net: Decimal
    saving_ratio: Decimal
    
    @property
    def month_name(self) -> str:
        months = [
            'يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو',
            'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'
        ]
        return months[self.month - 1]

@dataclass
class FinancialReport:
    period: str
    total_income: Decimal
    total_expense: Decimal
    net: Decimal
    saving_ratio: Decimal
    monthly_summaries: List[MonthlySummary]
    details: dict
