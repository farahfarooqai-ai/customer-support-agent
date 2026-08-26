import { Order } from "@/types";

export default function OrderCard({
  order,
}: {
  order: Order;
}) {
  return (
    <div className="rounded-xl border bg-white p-5">
      <div className="flex items-center justify-between">
        <h2 className="font-semibold">
          Order #{order.id}
        </h2>

        <span className="rounded-full bg-slate-100 px-3 py-1 text-sm">
          {order.status}
        </span>
      </div>

      <p className="mt-4 text-lg font-semibold">
        ${order.total.toFixed(2)}
      </p>

      <p className="mt-1 text-sm text-slate-500">
        {order.created_at}
      </p>
    </div>
  );
}