{
  "name": "Kalpavriksha Lead Routing and Email Automation",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "kalpavriksha-lead-routing",
        "responseMode": "onReceived",
        "options": {}
      },
      "id": "webhook1",
      "name": "Receive Website Lead",
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 2,
      "position": [200, 300]
    },
    {
      "parameters": {
        "assignments": {
          "assignments": [
            {
              "name": "lead_id",
              "value": "={{ 'KVI-' + $now.toMillis() }}",
              "type": "string"
            },
            {
              "name": "name",
              "value": "={{ $json.body.name }}",
              "type": "string"
            },
            {
              "name": "email",
              "value": "={{ $json.body.email }}",
              "type": "string"
            },
            {
              "name": "project_type",
              "value": "={{ $json.body.project_type }}",
              "type": "string"
            },
            {
              "name": "budget_inr",
              "value": "={{ Number($json.body.budget_inr) }}",
              "type": "number"
            },
            {
              "name": "received_at",
              "value": "={{ $now.toISO() }}",
              "type": "string"
            }
          ]
        },
        "options": {}
      },
      "id": "edit1",
      "name": "Prepare Lead",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [420, 300]
    },
    {
      "parameters": {
        "rules": {
          "values": [
            {
              "conditions": {
                "options": {
                  "caseSensitive": false,
                  "typeValidation": "strict"
                },
                "conditions": [
                  {
                    "leftValue": "={{ $json.project_type }}",
                    "rightValue": "home",
                    "operator": {
                      "type": "string",
                      "operation": "equals"
                    }
                  }
                ],
                "combinator": "and"
              },
              "renameOutput": true,
              "outputKey": "Home"
            },
            {
              "conditions": {
                "options": {
                  "caseSensitive": false,
                  "typeValidation": "strict"
                },
                "conditions": [
                  {
                    "leftValue": "={{ $json.project_type }}",
                    "rightValue": "office",
                    "operator": {
                      "type": "string",
                      "operation": "equals"
                    }
                  }
                ],
                "combinator": "and"
              },
              "renameOutput": true,
              "outputKey": "Office"
            }
          ]
        },
        "options": {}
      },
      "id": "switch1",
      "name": "Route by Project Type",
      "type": "n8n-nodes-base.switch",
      "typeVersion": 3.2,
      "position": [640, 300]
    },
    {
      "parameters": {
        "assignments": {
          "assignments": [
            {
              "name": "assigned_designer",
              "value": "Designer A",
              "type": "string"
            },
            {
              "name": "status",
              "value": "Assigned",
              "type": "string"
            }
          ]
        },
        "options": {}
      },
      "id": "home1",
      "name": "Assign Designer A",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [860, 180]
    },
    {
      "parameters": {
        "assignments": {
          "assignments": [
            {
              "name": "assigned_designer",
              "value": "Designer B",
              "type": "string"
            },
            {
              "name": "status",
              "value": "Assigned",
              "type": "string"
            }
          ]
        },
        "options": {}
      },
      "id": "office1",
      "name": "Assign Designer B",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [860, 420]
    },
    {
      "parameters": {
        "conditions": {
          "options": {
            "typeValidation": "strict"
          },
          "conditions": [
            {
              "leftValue": "={{ $json.budget_inr }}",
              "rightValue": 1500000,
              "operator": {
                "type": "number",
                "operation": "gt"
              }
            }
          ],
          "combinator": "and"
        },
        "options": {}
      },
      "id": "if1",
      "name": "Check Priority Budget",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.2,
      "position": [1080, 300]
    },
    {
      "parameters": {
        "assignments": {
          "assignments": [
            {
              "name": "priority",
              "value": "Priority",
              "type": "string"
            },
            {
              "name": "status",
              "value": "Priority",
              "type": "string"
            }
          ]
        },
        "options": {}
      },
      "id": "priority1",
      "name": "Mark Priority",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [1300, 180]
    },
    {
      "parameters": {
        "operation": "append",
        "documentId": {
          "__rl": true,
          "value": "YOUR_GOOGLE_SHEET_ID",
          "mode": "id"
        },
        "sheetName": {
          "__rl": true,
          "value": "Leads",
          "mode": "name"
        },
        "columns": {
          "mappingMode": "autoMapInputData",
          "value": {}
        },
        "options": {}
      },
      "id": "sheet1",
      "name": "Save Lead to Google Sheets",
      "type": "n8n-nodes-base.googleSheets",
      "typeVersion": 4.5,
      "position": [1520, 300]
    },
    {
      "parameters": {
        "fromEmail": "YOUR_STUDIO_EMAIL",
        "toEmail": "YOUR_DESIGNER_EMAIL",
        "subject": "New Kalpavriksha Lead Assigned",
        "emailType": "text",
        "message": "New lead: {{ $json.name }} | Lead ID: {{ $json.lead_id }} | Project: {{ $json.project_type }} | Budget: {{ $json.budget_inr }} | Designer: {{ $json.assigned_designer }}"
      },
      "id": "designerEmail1",
      "name": "Notify Designer",
      "type": "n8n-nodes-base.emailSend",
      "typeVersion": 2.1,
      "position": [1740, 300]
    },
    {
      "parameters": {
        "fromEmail": "YOUR_STUDIO_EMAIL",
        "toEmail": "={{ $json.email }}",
        "subject": "We received your Kalpavriksha enquiry",
        "emailType": "text",
        "message": "Dear {{ $json.name }}, thank you for contacting Kalpavriksha Interiors. Your enquiry has been received. Your Lead ID is {{ $json.lead_id }}. Our team will contact you soon."
      },
      "id": "customerEmail1",
      "name": "Send Customer Confirmation",
      "type": "n8n-nodes-base.emailSend",
      "typeVersion": 2.1,
      "position": [1960, 300]
    }
  ],
  "connections": {
    "Receive Website Lead": {
      "main": [[{"node": "Prepare Lead", "type": "main", "index": 0}]]
    },
    "Prepare Lead": {
      "main": [[{"node": "Route by Project Type", "type": "main", "index": 0}]]
    },
    "Route by Project Type": {
      "main": [
        [{"node": "Assign Designer A", "type": "main", "index": 0}],
        [{"node": "Assign Designer B", "type": "main", "index": 0}]
      ]
    },
    "Assign Designer A": {
      "main": [[{"node": "Check Priority Budget", "type": "main", "index": 0}]]
    },
    "Assign Designer B": {
      "main": [[{"node": "Check Priority Budget", "type": "main", "index": 0}]]
    },
    "Check Priority Budget": {
      "main": [
        [{"node": "Mark Priority", "type": "main", "index": 0}],
        [{"node": "Save Lead to Google Sheets", "type": "main", "index": 0}]
      ]
    },
    "Mark Priority": {
      "main": [[{"node": "Save Lead to Google Sheets", "type": "main", "index": 0}]]
    },
    "Save Lead to Google Sheets": {
      "main": [[{"node": "Notify Designer", "type": "main", "index": 0}]]
    },
    "Notify Designer": {
      "main": [[{"node": "Send Customer Confirmation", "type": "main", "index": 0}]]
    }
  },
  "active": false,
  "settings": {
    "executionOrder": "v1"
  }
}
