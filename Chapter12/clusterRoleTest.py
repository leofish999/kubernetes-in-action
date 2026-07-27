from kubernetes import client, config
from kubernetes.client.rest import ApiException


def main():
    # 在 Pod 內執行時使用 ServiceAccount token
    config.load_incluster_config()

    v1 = client.CoreV1Api()

    try:
        pvs = v1.list_persistent_volume()

        print("可以 list persistentvolumes")
        for pv in pvs.items:
            print(pv.metadata.name)

    except ApiException as e:
        print("API Error:")
        print(e)


if __name__ == "__main__":
    main()