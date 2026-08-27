<template>
	<aside class="admin-sidebar">
		<div class="sidebar-top">
			<span class="sidebar-heading">관리자</span>
			<button
				class="sidebar-toggle"
				type="button"
				:aria-label="collapsed ? '사이드바 열기' : '사이드바 닫기'"
				:title="collapsed ? '사이드바 열기' : '사이드바 닫기'"
				@click="$emit('toggle')"
			>
				<span aria-hidden="true">{{ collapsed ? "›" : "‹" }}</span>
			</button>
		</div>
		<button
			v-for="item in menus"
			:key="item.id"
			class="sidebar-menu"
			:class="{ active: activeMenu === item.id }"
			:title="collapsed ? item.label : undefined"
			@click="$emit('select', item.id)"
		>
			<span class="menu-icon">{{ item.icon }}</span>
			<span class="menu-label">{{ item.label }}</span>
		</button>
	</aside>
</template>

<script setup>
defineProps({
	menus: { type: Array, required: true },
	activeMenu: { type: String, required: true },
	collapsed: { type: Boolean, default: false },
});

defineEmits(["select", "toggle"]);
</script>
