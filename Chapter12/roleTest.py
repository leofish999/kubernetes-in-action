import os
from kubernetes import client, config

def list_k8s_services():
    # 1. 自動載入 Pod 內掛載的 ServiceAccount Token 與認證資訊
    config.load_incluster_config()

    # 2. 建立 CoreV1Api 客戶端 (Service 屬於 Core V1 API)
    v1 = client.CoreV1Api()

    # 取得目前 Pod 所在的 Namespace (亦可手動指定如 'default')
    try:
        with open("/var/run/secrets/kubernetes.io/serviceaccount/namespace", "r") as f:
            current_namespace = f.read().strip()
    except FileNotFoundError:
        current_namespace = "default"

    print(f"--- 正在查詢 Namespace [{current_namespace}] 中的 Services ---")
    
    # 3. 查詢指定 Namespace 下的所有 Services
    services = v1.list_namespaced_service(namespace=current_namespace)
    for svc in services.items:
        print(f"Service 名稱: {svc.metadata.name}")
        print(f"  Cluster IP: {svc.spec.cluster_ip}")
        print(f"  Type:       {svc.spec.type}")
        print("-" * 30)

    # 若需要查詢『所有 Namespace』的 Service (需搭配 ClusterRole 權限)：
    # all_services = v1.list_service_for_all_namespaces()

if __name__ == "__main__":
    list_k8s_services()