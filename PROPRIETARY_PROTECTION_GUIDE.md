# 🛡️ Proprietary Software Protection & Licensing Guide

*Reference guide for protecting proprietary applications and licensing*

---

## 🔐 **GitHub Private Repository Invitation System**

### **How GitHub Invitations Work:**

1. **Client Needs GitHub Account**: Yes, the invited person **must have a GitHub account** to access private repositories
2. **Invitation Process**:
   ```
   Repository Settings → Manage Access → Invite a collaborator
   → Enter their GitHub username or email
   → Choose permission level (Read, Write, Admin)
   ```
3. **Client Experience**:
   - Receives email invitation
   - Clicks "Accept invitation" 
   - Gets access to the private repository
   - Can clone/download but permissions are controlled

### **Alternative for Clients Without GitHub:**
- **Release with access tokens**: Create a release and share a time-limited download link
- **Git bundle**: Create a `.bundle` file that doesn't require GitHub access
- **Use other private Git services**: GitLab, Bitbucket, or self-hosted solutions

---

## 🛡️ **Proprietary Application Protection & Licensing**

### **Code Signing for Proprietary Software:**

#### **1. Package Signing (Recommended)**
```bash
# Generate GPG key for signing
gpg --gen-key

# Sign your package
gpg --armor --detach-sign togai-react-agent-v1.0.zip

# Creates togai-react-agent-v1.0.zip.asc signature file
```

#### **2. Digital Certificates (Professional)**
- **Code Signing Certificates**: From DigiCert, Sectigo, or similar CA
- **Cost**: $200-500/year
- **Benefits**: Trusted by operating systems, removes security warnings

#### **3. Checksum Verification**
```bash
# Create checksums for verification
sha256sum togai-react-agent-v1.0.zip > checksums.txt
md5sum togai-react-agent-v1.0.zip >> checksums.txt

# Sign the checksums
gpg --clearsign checksums.txt
```

### **Proprietary License Options:**

#### **1. Custom Proprietary License (Recommended)**
```text
PROPRIETARY SOFTWARE LICENSE AGREEMENT

Copyright (c) 2025 [Your Company Name]. All rights reserved.

GRANT OF LICENSE:
Subject to the terms of this Agreement, [Your Company] grants you a 
non-exclusive, non-transferable license to use this software solely 
for your internal business purposes.

RESTRICTIONS:
- You may NOT distribute, share, or transfer this software
- You may NOT reverse engineer, decompile, or disassemble
- You may NOT create derivative works
- You may NOT remove copyright notices

TERMINATION:
This license terminates automatically if you breach any terms.

NO WARRANTY:
This software is provided "AS IS" without warranty of any kind.
```

#### **2. Commercial License Templates:**
- **Single-User License**: One person/organization only
- **Site License**: Specific location/office only  
- **Enterprise License**: Organization-wide with restrictions
- **Evaluation License**: Time-limited trial version

#### **3. Professional License Services:**
- **LegalZoom**: Custom software licenses
- **Rocket Lawyer**: Technology licensing agreements
- **Local IP Attorney**: Most comprehensive protection

### **Technical Protection Measures:**

#### **1. License Key System**
```python
# Add to your package
class LicenseValidator:
    def __init__(self, license_key, client_id):
        self.license_key = license_key
        self.client_id = client_id
    
    def validate(self):
        # Check license against your server
        # Validate client_id matches license
        # Check expiration date
        pass
```

#### **2. Client Identification**
```python
# Add unique client tracking
import uuid
import platform

def generate_client_fingerprint():
    machine_id = str(uuid.getnode())  # MAC address
    system_info = platform.system() + platform.release()
    return hashlib.sha256(f"{machine_id}{system_info}".encode()).hexdigest()
```

#### **3. Usage Monitoring**
```python
# Optional: Track usage (with client consent)
def log_usage(client_id, action):
    # Send encrypted usage data to your server
    # Helps detect unauthorized distribution
    pass
```

### **Distribution Contract Template:**

```text
SOFTWARE DISTRIBUTION AGREEMENT

Client: [CLIENT_NAME]
Software: Togai ReAct Agent v1.0
Date: [DATE]

TERMS:
1. This software is licensed, not sold
2. Client agrees NOT to distribute, share, or transfer
3. Client will protect software from unauthorized access
4. License is valid for [DURATION] from delivery date
5. Support provided for [SUPPORT_PERIOD]

CONSEQUENCES OF BREACH:
- Immediate license termination
- Legal action for damages
- No refund of licensing fees

Client Signature: _________________ Date: _________
Your Signature: __________________ Date: _________
```

## 🎯 **My Recommendations for Your Package:**

### **For GitHub Distribution:**
1. **Private repository** with signed commits
2. **Time-limited access** (remove collaborators after download)
3. **Release notes** with usage restrictions clearly stated

### **For Maximum Protection:**
1. **Custom proprietary license** (see template above)
2. **GPG signing** of all packages
3. **Client-specific licensing** with unique identifiers
4. **Distribution agreement** signed before delivery

### **Implementation Steps:**
```bash
# 1. Add license file to your package
echo "PROPRIETARY LICENSE - SEE LICENSE.txt" > client_distribute/LICENSE.txt

# 2. Add client identification to package
echo "Licensed to: [CLIENT_NAME]" > client_distribute/CLIENT_LICENSE.txt
echo "License ID: [UNIQUE_ID]" >> client_distribute/CLIENT_LICENSE.txt

# 3. Sign the package
tar -czf togai-react-agent-v1.0-[CLIENT_ID].tar.gz client_distribute/
gpg --armor --detach-sign togai-react-agent-v1.0-[CLIENT_ID].tar.gz

# 4. Create checksums
sha256sum togai-react-agent-v1.0-[CLIENT_ID].tar.gz > checksums.txt
```

---

*Created: August 9, 2025 | Reference guide for proprietary software protection*
