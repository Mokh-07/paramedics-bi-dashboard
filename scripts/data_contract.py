"""
DATA CONTRACT - Sprint 01
=========================
Ce fichier définit le mapping entre les fichiers CSV bruts et les colonnes
nécessaires pour calculer les métriques business (Sprint 02).

Utilisé par: data_analyzer.py (Sprint 02)
"""

# =============================================================================
# SCHÉMAS DES FICHIERS ERP (12 fichiers avec reconstruction de header)
# =============================================================================

SCHEMAS = {
    # -------------------------------------------------------------------------
    # RÉFÉRENTIELS CLIENTS
    # -------------------------------------------------------------------------
    "customer.csv": [
        "id", "company_code", "code", "designation", "designation_sec",
        "address", "city", "country", "phone", "fax", "mobile", "email",
        "tax_number", "trade_register", "website", "category_code",
        "payment_mode_code", "payment_terms", "credit_limit", "currency_code",
        "price_list_code", "discount_rate", "is_active", "is_blocked",
        "balance", "notes", "creation_date", "user_code", "user_name",
        "branch_code", "store_code", "partner_code", "extra_1", "extra_2", "extra_3"
    ],
    
    "customer_balance.csv": [
        "id", "company_code", "customer_code", "debit_amount", "credit_amount",
        "document_code", "document_type", "transaction_date", "invoice_code",
        "branch_code", "document_number", "currency_code", "currency_amount",
        "currency_rate", "payment_code", "payment_rate", "payment_amount",
        "journal_code", "journal_date", "period_code", "memo"
    ],
    
    "customer_category.csv": [
        "id", "company_code", "code", "designation", "designation_sec",
        "parent_code", "is_active", "notes", "user_code", "extra_1"
    ],
    
    "customer_contact.csv": [
        "id", "company_code", "customer_code", "contact_name", "position",
        "phone", "mobile", "email", "notes"
    ],
    
    # -------------------------------------------------------------------------
    # PAIEMENTS AR (Accounts Receivable - Clients)
    # -------------------------------------------------------------------------
    "AR_payment.csv": [
        "id", "code", "company_code", "customer_code", "partner_code",
        "payment_type", "memo", "amount", "applied_amount",
        "account_code", "branch_code", "is_cancelled",
        "payment_date", "creation_date", "timestamp",
        "user_code", "user_name",
        "currency_code", "currency_amount", "currency_rate",
        "is_validated", "is_blocked",
        "extra_1", "extra_2", "extra_3", "extra_4", "extra_5",
        "extra_6", "extra_7", "extra_8", "extra_9"
    ],
    
    "payment_details.csv": [
        "id", "payment_code", "invoice_code", "applied_amount", "discount_amount",
        "currency_amount", "currency_rate", "debit_amount", "credit_amount",
        "document_type", "memo"
    ],
    
    "payment_order.csv": [
        "id", "code", "company_code", "order_date",
        "currency_code",
        "branch_code", "payment_type", "account_code",
        "creation_date", "timestamp",
        "amount", "currency_amount", "applied_amount",
        "memo", "currency_rate", "user_name",
        "extra_1", "customer_code"
    ],
    
    "payment_order_details.csv": [
        "id", "order_code", "invoice_code", "amount", "currency_amount",
        "currency_rate", "memo"
    ],
    
    # -------------------------------------------------------------------------
    # PAIEMENTS AP (Accounts Payable - Fournisseurs)
    # -------------------------------------------------------------------------
    "AP_payment.csv": [
        "id", "code", "company_code", "supplier_code", "partner_code",
        "payment_type", "memo", "amount", "applied_amount",
        "account_code", "branch_code", "is_cancelled",
        "payment_date", "creation_date", "timestamp",
        "user_code", "user_name",
        "currency_code", "currency_amount", "currency_rate",
        "is_validated", "is_blocked",
        "extra_1", "extra_2", "extra_3", "extra_4", "extra_5",
        "extra_6", "extra_7", "extra_8", "extra_9"
    ],
    
    # -------------------------------------------------------------------------
    # RÉFÉRENTIELS FOURNISSEURS
    # -------------------------------------------------------------------------
    "supplier.csv": [
        "id", "company_code", "code", "is_active",
        "extra_1", "extra_2",
        "designation", "designation_sec", "designation_alt", "designation_alt2",
        "category_code", "country", "payment_mode_code", "is_blocked",
        "balance", "extra_3",
        "currency_code",
        "user_name", "creation_date", "timestamp",
        "branch_code", "extra_4", "extra_5", "extra_6", "extra_7",
        "extra_8", "extra_9", "extra_10", "extra_11", "extra_12",
        "extra_13", "extra_14", "extra_15", "extra_16"
    ],
    
    "item_supplier.csv": [
        "id", "company_code", "item_code", "supplier_code", "supplier_item_code",
        "supplier_item_name", "unit_price", "currency_code", "min_quantity",
        "lead_time_days", "is_preferred", "notes"
    ],
    
    # -------------------------------------------------------------------------
    # DEVISES
    # -------------------------------------------------------------------------
    "currency.csv": [
        "code", "iso_code", "designation_ar", "designation_fr", 
        "decimal_places", "sub_unit_ar", "sub_unit_fr"
    ],
    
    "currency_rate.csv": [
        "id", "company_code", "currency_code", "rate", "rate_date",
        "user_code", "creation_date", "modification_date"
    ],
    
    # -------------------------------------------------------------------------
    # STOCK / INVENTAIRE
    # -------------------------------------------------------------------------
    "inventory.csv": [
        "id", "code", "company_code", "store_code", "inventory_date",
        "status", "is_validated", "total_items", "total_value",
        "creation_date", "user_code", "user_name", "notes", "branch_code", "period_code"
    ],
    
    "inventory_details.csv": [
        "id", "inventory_code", "item_code", "item_designation", "unit_code",
        "theoretical_qty", "counted_qty", "difference_qty", "unit_cost",
        "total_cost", "store_code", "location_code", "batch_number",
        "expiry_date", "serial_number", "notes", "is_validated",
        "user_code", "creation_date", "extra_1"
    ],
}

# =============================================================================
# DATA CONTRACT - Mapping Colonnes → Métriques Business
# =============================================================================

METRICS_CONTRACT = {
    # -------------------------------------------------------------------------
    # DSO (Days Sales Outstanding) - Délai moyen de paiement
    # -------------------------------------------------------------------------
    "dso": {
        "description": "Délai moyen de recouvrement des créances clients",
        "sources": {
            "customer_balance": {
                "columns": ["customer_code", "debit_amount", "credit_amount", 
                           "transaction_date", "document_type", "currency_code"],
                "filters": {"document_type": [1, 2]},  # 1=Facture, 2=Paiement
            },
            "AR_payment": {
                "columns": ["customer_code", "amount", "payment_date", "creation_date"],
            }
        },
        "formula": "DSO = (AR / Revenue) × Days in Period",
        "unit": "jours"
    },
    
    # -------------------------------------------------------------------------
    # Concentration Client
    # -------------------------------------------------------------------------
    "customer_concentration": {
        "description": "% du CA réalisé par les Top N clients",
        "sources": {
            "customer_balance": {
                "columns": ["customer_code", "debit_amount", "company_code"],
                "filters": {"document_type": 1},  # Factures uniquement
            },
            "customer": {
                "columns": ["code", "designation", "category_code"],
            }
        },
        "formula": "Concentration = Sum(Top N revenue) / Total Revenue × 100",
        "thresholds": {
            "high_risk": 65,   # >65% = risque élevé
            "medium_risk": 50, # >50% = risque moyen
        }
    },
    
    # -------------------------------------------------------------------------
    # Exposition Devises
    # -------------------------------------------------------------------------
    "currency_exposure": {
        "description": "Montants en devises étrangères et risque de change",
        "sources": {
            "customer_balance": {
                "columns": ["currency_code", "currency_amount", "currency_rate"],
            },
            "currency_rate": {
                "columns": ["currency_code", "rate", "rate_date"],
            }
        },
        "valid_currencies": ["TND", "LYD", "USD", "EUR"],
        "base_currency": "TND"
    },
    
    # -------------------------------------------------------------------------
    # Rotation des Stocks
    # -------------------------------------------------------------------------
    "inventory_turnover": {
        "description": "Ratio de rotation des stocks",
        "sources": {
            "inventory_details": {
                "columns": ["item_code", "counted_qty", "unit_cost", "total_cost"],
            }
        },
        "formula": "Turnover = COGS / Average Inventory",
        "thresholds": {
            "slow_moving": 1.5,  # <1.5 = rotation lente
            "optimal": 4.0,     # >4 = bonne rotation
        }
    },
    
    # -------------------------------------------------------------------------
    # AR/AP Ratio
    # -------------------------------------------------------------------------
    "ar_ap_ratio": {
        "description": "Ratio créances clients / dettes fournisseurs",
        "sources": {
            "customer_balance": {
                "columns": ["debit_amount", "credit_amount"],
            },
            "AP_payment": {
                "columns": ["amount", "applied_amount"],
            }
        },
        "formula": "AR/AP = Total AR / Total AP",
        "interpretation": {
            ">1.5": "Trop de créances non recouvrées",
            "1.0-1.5": "Équilibré",
            "<1.0": "Bonne gestion mais vérifier liquidité"
        }
    }
}

# =============================================================================
# CHEMINS STANDARDISÉS (clés uniformes pour dfs)
# =============================================================================

STANDARD_PATHS = {
    # Référentiels Clients
    "customer": "Référentiels Clients/customer.csv",
    "customer_balance": "Référentiels Clients/customer_balance.csv",
    "customer_category": "Référentiels Clients/customer_category.csv",
    "customer_contact": "Référentiels Clients/customer_contact.csv",
    
    # Paiements AR
    "ar_payment": "AR_Payments/payment.csv",
    "ar_payment_details": "AR_Payments/payment_details.csv",
    "ar_payment_order": "AR_Payments/payment_order.csv",
    "ar_payment_order_details": "AR_Payments/payment_order_details.csv",
    
    # Paiements AP
    "ap_payment": "AP_Payments/payment.csv",
    "ap_payment_order": "AP_Payments/payment_order.csv",
    
    # Fournisseurs
    "supplier": "Référentiel Fournisseurs/supplier.csv",
    "item_supplier": "Référentiel Fournisseurs/item_supplier.csv",
    
    # Devises
    "currency": "Devises/currency.csv",
    "currency_rate": "Devises/currency_rate.csv",
    
    # Stock
    "inventory": "Stock actuel (pour un réassort actionnable)/inventory.csv",
    "inventory_details": "Stock actuel (pour un réassort actionnable)/inventory_details.csv",
}

# =============================================================================
# RÈGLES DE VALIDATION
# =============================================================================

VALIDATION_RULES = {
    "amount_positive": {
        "columns": ["amount", "debit_amount", "credit_amount", "currency_amount"],
        "rule": ">= 0",
        "action": "flag"  # flag, drop, or fix
    },
    "rate_positive": {
        "columns": ["rate", "currency_rate"],
        "rule": "> 0",
        "action": "flag"
    },
    "valid_currency": {
        "columns": ["currency_code"],
        "rule": "in ['TND', 'LYD', 'USD', 'EUR']",
        "action": "flag"
    },
    "date_range": {
        "columns": ["transaction_date", "payment_date", "creation_date"],
        "rule": "between 2020-01-01 and today",
        "action": "flag"
    }
}

# =============================================================================
# TYPES DE DONNÉES ATTENDUS
# =============================================================================

COLUMN_TYPES = {
    # IDs
    "id": "int64",
    "company_code": "int64",
    "customer_code": "int64",
    "supplier_code": "int64",
    "branch_code": "int64",
    "store_code": "int64",
    
    # Montants
    "amount": "float64",
    "debit_amount": "float64",
    "credit_amount": "float64",
    "currency_amount": "float64",
    "total_cost": "float64",
    
    # Taux
    "rate": "float64",
    "currency_rate": "float64",
    "discount_rate": "float64",
    
    # Dates
    "transaction_date": "datetime64",
    "payment_date": "datetime64",
    "creation_date": "datetime64",
    "rate_date": "datetime64",
    
    # Texte
    "designation": "string",
    "currency_code": "string",
    "memo": "string",
    
    # Booléens
    "is_active": "bool",
    "is_cancelled": "bool",
    "is_validated": "bool",
}


if __name__ == "__main__":
    print("📋 DATA CONTRACT - Sprint 01")
    print("=" * 60)
    print(f"📁 Fichiers avec schéma défini: {len(SCHEMAS)}")
    print(f"📊 Métriques contractualisées: {len(METRICS_CONTRACT)}")
    print(f"🔑 Chemins standardisés: {len(STANDARD_PATHS)}")
    print(f"✅ Règles de validation: {len(VALIDATION_RULES)}")
