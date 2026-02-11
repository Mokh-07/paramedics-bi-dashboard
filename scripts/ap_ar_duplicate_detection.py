# ============================================================================
# DÉTECTION ET EXCLUSION DES FICHIERS DUPLIQUÉS AP/AR
# ============================================================================
# Ce code doit être ajouté au notebook Data_clean_v3.ipynb
# APRÈS le chargement des fichiers (cellule "Chargement de tous les fichiers")
# et AVANT le "Résumé des données"
# ============================================================================

import hashlib

def compute_df_hash(df) -> str:
    """Calcule le hash MD5 du contenu d'un DataFrame."""
    return hashlib.md5(df.to_csv(index=False).encode()).hexdigest()

def detect_ap_ar_duplicates(dfs: dict) -> list:
    """Détecte les fichiers AP_Payments qui sont des doublons de AR_Payments."""
    duplicates = []
    ap_files = {k: v for k, v in dfs.items() if 'AP_Payments' in k}
    ar_files = {k: v for k, v in dfs.items() if 'AR_Payments' in k}
    
    for ap_key, ap_df in ap_files.items():
        ap_filename = ap_key.split('/')[-1]
        ap_hash = compute_df_hash(ap_df)
        
        for ar_key, ar_df in ar_files.items():
            ar_filename = ar_key.split('/')[-1]
            
            if ap_filename == ar_filename:
                ar_hash = compute_df_hash(ar_df)
                
                if ap_hash == ar_hash:
                    duplicates.append({
                        'ap_key': ap_key,
                        'ar_key': ar_key,
                        'filename': ap_filename,
                        'hash': ap_hash,
                        'rows': len(ap_df)
                    })
    
    return duplicates

# Détection des doublons
duplicates_found = detect_ap_ar_duplicates(dfs)

print(f"\n🔍 DÉTECTION DES DOUBLONS AP/AR")
print(f"{'='*60}")

if duplicates_found:
    print(f"⚠️  {len(duplicates_found)} fichier(s) doublon(s) détecté(s):")
    for dup in duplicates_found:
        print(f"   📄 {dup['filename']} (MD5: {dup['hash'][:8]}...)")
        print(f"      - AP: {dup['ap_key']}")
        print(f"      - AR: {dup['ar_key']}")
        print(f"      - Lignes: {dup['rows']}")
    
    # Exclusion des fichiers AP dupliqués
    print(f"\n🗑️  Exclusion des fichiers AP_Payments (doublons):")
    for dup in duplicates_found:
        if dup['ap_key'] in dfs:
            del dfs[dup['ap_key']]
            print(f"   ✅ Exclu: {dup['ap_key']}")
    
    print(f"\n📊 Fichiers restants après exclusion: {len(dfs)}")
else:
    print("✅ Aucun doublon AP/AR détecté.")

print(f"{'='*60}")
