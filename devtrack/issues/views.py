from django.shortcuts import render

# Create your views here.
import json
import os
from datetime import datetime
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from issues.models import Reporter, Issue, CriticalIssue, LowPriorityIssue

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ISSUES_FILE = os.path.join(BASE_DIR, 'issues.json')
REPORTERS_FILE = os.path.join(BASE_DIR, 'reporters.json')


def read_json(filepath):
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r') as f:
        content = f.read().strip()
        return json.loads(content) if content else []


def write_json(filepath, data):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)


# ---------- Reporters ----------

@csrf_exempt
@require_http_methods(["GET", "POST"])
def reporters_view(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            reporter = Reporter(
                id=data.get('id'),
                name=data.get('name'),
                email=data.get('email'),
                team=data.get('team'),
            )
            reporter.validate()
        except (ValueError, TypeError) as e:
            return JsonResponse({'error': str(e)}, status=400)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON body'}, status=400)

        reporters = read_json(REPORTERS_FILE)

        # NEW: Check for duplicate ID
        if any(r['id'] == reporter.id for r in reporters):
            return JsonResponse({'error': f'Reporter with id {reporter.id} already exists'}, status=400)

        reporters.append(reporter.to_dict())
        write_json(REPORTERS_FILE, reporters)

        return JsonResponse(reporter.to_dict(), status=201)

    # GET — this part stays exactly as you have it, no changes needed
    reporters = read_json(REPORTERS_FILE)
    reporter_id = request.GET.get('id')

    if reporter_id is not None:
        for r in reporters:
            if r['id'] == int(reporter_id):
                return JsonResponse(r, status=200)
        return JsonResponse({'error': 'Reporter not found'}, status=404)

    return JsonResponse(reporters, safe=False, status=200)

    # GET
    reporters = read_json(REPORTERS_FILE)
    reporter_id = request.GET.get('id')

    if reporter_id is not None:
        for r in reporters:
            if r['id'] == int(reporter_id):
                return JsonResponse(r, status=200)
        return JsonResponse({'error': 'Reporter not found'}, status=404)

    return JsonResponse(reporters, safe=False, status=200)


# ---------- Issues ----------

@csrf_exempt
@require_http_methods(["GET", "POST"])
def issues_view(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            priority = data.get('priority')

            common_args = dict(
                id=data.get('id'),
                title=data.get('title'),
                description=data.get('description'),
                status=data.get('status'),
                priority=priority,
                reporter_id=data.get('reporter_id'),
                created_at=str(datetime.now()),
            )

            if priority == 'critical':
                issue = CriticalIssue(**common_args)
            elif priority == 'low':
                issue = LowPriorityIssue(**common_args)
            else:
                issue = Issue(**common_args)

            issue.validate()
        except (ValueError, TypeError) as e:
            return JsonResponse({'error': str(e)}, status=400)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON body'}, status=400)

        issues = read_json(ISSUES_FILE)
        issues.append(issue.to_dict())
        write_json(ISSUES_FILE, issues)

        response_data = issue.to_dict()
        response_data['message'] = issue.describe()
        return JsonResponse(response_data, status=201)

    # GET
    issues = read_json(ISSUES_FILE)
    issue_id = request.GET.get('id')
    status_filter = request.GET.get('status')

    if issue_id is not None:
        for i in issues:
            if i['id'] == int(issue_id):
                return JsonResponse(i, status=200)
        return JsonResponse({'error': 'Issue not found'}, status=404)

    if status_filter is not None:
        filtered = [i for i in issues if i.get('status') == status_filter]
        return JsonResponse(filtered, safe=False, status=200)

    return JsonResponse(issues, safe=False, status=200)